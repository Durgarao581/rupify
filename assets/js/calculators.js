/* Rupify calculators. Each compute(v) returns what the page shows. All maths runs in the browser. */
(function () {
  "use strict";
  var R = window.Rupify, F = R.fmt, C = (R.calcs = R.calcs || {});
  var INFL = 0.06; // inflation assumption used only in plain-language notes

  function tipRows(title, rows) {
    return "<b>" + title + "</b>" + rows.map(function (r) { return '<span><i class="dot ' + r[0] + '"></i> ' + r[1] + ": " + F.inr(r[2]) + "</span>"; }).join("<br>");
  }
  function pctOf(a, b) { return b ? (a / b) * 100 : 0; }

  /* ---------- SIP family (SIP, step-up SIP) ---------- */
  function simulateSIP(P, rate, years, stepUp) {
    var i = rate / 1200, n = Math.round(years * 12), bal = 0, inv = 0, cur = P, yearly = [];
    for (var m = 1; m <= n; m++) {
      if (m > 1 && (m - 1) % 12 === 0) cur = cur * (1 + (stepUp || 0) / 100);
      bal = (bal + cur) * (1 + i); // instalment at start of month (how fund houses and most calculators do it)
      inv += cur;
      if (m % 12 === 0 || m === n) yearly.push({ y: Math.ceil(m / 12), inv: inv, val: bal, sip: cur });
    }
    return { value: bal, invested: inv, yearly: yearly, lastSip: cur };
  }
  function sipResult(v, s, title) {
    var gain = s.value - s.invested, real = s.value / Math.pow(1 + INFL, v.years);
    var mult = s.invested ? s.value / s.invested : 0;
    var labels = s.yearly.map(function (r) { return "Y" + r.y; });
    var insight = "Your money grows to <b>" + F.short(s.value) + "</b>, about <b>" + mult.toFixed(1) + "×</b> what you put in. " +
      "<b>" + Math.round(pctOf(gain, s.value)) + "%</b> of the final amount is returns. " +
      "With prices rising about 6% a year, that's worth roughly <b>" + F.short(real) + "</b> in today's money.";
    return {
      big: s.value, bigLabel: "Estimated value after " + v.years + (v.years == 1 ? " year" : " years"),
      stats: [
        { k: "Invested", v: F.inr(s.invested), dot: "ink" },
        { k: "Est. returns", v: F.inr(gain), dot: "mari" }
      ],
      donut: [{ v: s.invested, cls: "ink" }, { v: gain, cls: "mari" }],
      insight: insight,
      shareText: title + ": " + F.inr(s.value) + " after " + v.years + " years",
      chart: {
        kind: "area", aria: "Growth of investment by year", labels: labels,
        series: [
          { name: "Total value", cls: "mari", values: s.yearly.map(function (r) { return r.val; }) },
          { name: "Amount invested", cls: "ink", values: s.yearly.map(function (r) { return r.inv; }) }
        ],
        tip: function (i) { var r = s.yearly[i]; return tipRows("End of year " + r.y, [["ink", "Invested", r.inv], ["mari", "Value", r.val]]); }
      },
      table: {
        head: ["Year", "Monthly SIP", "Invested so far", "Returns so far", "Value"],
        rows: s.yearly.map(function (r) { return { cells: [r.y, F.inr(r.sip), F.inr(r.inv), F.inr(r.val - r.inv), F.inr(r.val)] }; })
      }
    };
  }
  C.sip = { compute: function (v) { return sipResult(v, simulateSIP(v.amount, v.rate, v.years, 0), "SIP"); } };
  C.stepup = {
    compute: function (v) {
      var s = simulateSIP(v.amount, v.rate, v.years, v.step), flat = simulateSIP(v.amount, v.rate, v.years, 0);
      var r = sipResult(v, s, "Step-up SIP");
      r.stats.push({ k: "Last monthly SIP", v: F.inr(s.lastSip) });
      r.insight += " Raising your SIP by " + v.step + "% a year adds <b>" + F.short(s.value - flat.value) + "</b> compared with keeping it flat at " + F.inr(v.amount) + ".";
      return r;
    }
  };

  /* ---------- Lumpsum ---------- */
  C.lumpsum = {
    compute: function (v) {
      var yearly = [];
      for (var y = 1; y <= v.years; y++) yearly.push({ y: y, inv: v.amount, val: v.amount * Math.pow(1 + v.rate / 100, y) });
      var val = yearly[yearly.length - 1].val, gain = val - v.amount;
      var double = Math.log(2) / Math.log(1 + v.rate / 100);
      return {
        big: val, bigLabel: "Estimated value after " + v.years + (v.years == 1 ? " year" : " years"),
        stats: [{ k: "Invested", v: F.inr(v.amount), dot: "ink" }, { k: "Est. returns", v: F.inr(gain), dot: "mari" }],
        donut: [{ v: v.amount, cls: "ink" }, { v: gain, cls: "mari" }],
        insight: "At " + v.rate + "% a year your money doubles about every <b>" + double.toFixed(1) + " years</b>. After " + v.years + " years it's <b>" + (val / v.amount).toFixed(1) + "×</b> the original amount, or about <b>" + F.short(val / Math.pow(1 + INFL, v.years)) + "</b> in today's money.",
        shareText: "Lumpsum: " + F.inr(val) + " after " + v.years + " years",
        chart: {
          kind: "area", aria: "Growth by year", labels: yearly.map(function (r) { return "Y" + r.y; }),
          series: [{ name: "Total value", cls: "mari", values: yearly.map(function (r) { return r.val; }) }, { name: "Amount invested", cls: "ink", values: yearly.map(function (r) { return r.inv; }) }],
          tip: function (i) { var r = yearly[i]; return tipRows("End of year " + r.y, [["ink", "Invested", r.inv], ["mari", "Value", r.val]]); }
        },
        table: { head: ["Year", "Invested", "Returns so far", "Value"], rows: yearly.map(function (r) { return { cells: [r.y, F.inr(r.inv), F.inr(r.val - r.inv), F.inr(r.val)] }; }) }
      };
    }
  };

  /* ---------- Loans ---------- */
  function emiOf(P, rate, n) { var i = rate / 1200; if (!i) return P / n; var f = Math.pow(1 + i, n); return (P * i * f) / (f - 1); }
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  function monthLabel(k) { var d = new Date(); d.setDate(1); d.setMonth(d.getMonth() + k); return MONTHS[d.getMonth()] + " " + d.getFullYear(); }

  /* opts: {extraMonthly, lump, lumpMonth, yearlyExtra, mode:'tenure'|'emi'} */
  function amortise(P, rate, n, opts) {
    opts = opts || {};
    var i = rate / 1200, emi = emiOf(P, rate, n), bal = P, m = 0, totI = 0, totP = 0, months = [], baseEmi = emi;
    while (bal > 0.5 && m < 1200) {
      m++;
      var int = bal * i, prin = Math.min(bal, emi - int), extra = 0;
      if (opts.extraMonthly) extra += opts.extraMonthly;
      if (opts.yearlyExtra && m % 12 === 0) extra += opts.yearlyExtra;
      if (opts.lump && m === opts.lumpMonth) extra += opts.lump;
      extra = Math.min(extra, bal - prin);
      bal -= prin + extra; totI += int; totP += prin + extra;
      months.push({ m: m, emi: Math.min(emi, prin + int), int: int, prin: prin, extra: extra, bal: Math.max(0, bal) });
      if (opts.mode === "emi" && extra > 0 && bal > 0.5 && m < n) emi = emiOf(bal, rate, n - m);
    }
    return { emi: baseEmi, lastEmi: emi, months: months, totalInterest: totI, totalPaid: totP + totI, tenure: m };
  }
  function yearlyRows(a) {
    var rows = [], cur = null;
    a.months.forEach(function (x) {
      var y = Math.ceil(x.m / 12);
      if (!cur || cur.y !== y) { cur = { y: y, prin: 0, int: 0, extra: 0, bal: 0, sub: [] }; rows.push(cur); }
      cur.prin += x.prin + x.extra; cur.int += x.int; cur.bal = x.bal;
      cur.sub.push([monthLabel(x.m - 1), F.inr(x.prin + x.extra), F.inr(x.int), F.inr(x.prin + x.int + x.extra), F.inr(x.bal)]);
    });
    return rows;
  }
  function loanResult(v, kind) {
    var n = v.unit === "months" ? Math.round(v.tenure) : Math.round(v.tenure * 12);
    var a = amortise(v.amount, v.rate, n);
    var withExtra = amortise(v.amount, v.rate, n, { yearlyExtra: a.emi, mode: "tenure" });
    var saveI = a.totalInterest - withExtra.totalInterest, saveM = a.tenure - withExtra.tenure;
    var rows = yearlyRows(a);
    var ratio = a.totalInterest / v.amount;
    var insight = "You'll pay <b>" + F.short(a.totalInterest) + "</b> in interest, which is <b>" + Math.round(ratio * 100) + "%</b> of the amount you borrow. ";
    if (n >= 36 && saveM > 0) insight += "Paying just one extra EMI each year would close the loan <b>" + F.years(saveM) + "</b> early and save about <b>" + F.short(saveI) + "</b>. <a href=\"../loan-prepayment-calculator/\">Try the prepayment calculator</a>.";
    else insight += "A shorter tenure raises the EMI but cuts the total interest you pay.";
    return {
      big: a.emi, bigLabel: "Monthly EMI",
      stats: [
        { k: "Principal", v: F.inr(v.amount), dot: "ink" },
        { k: "Total interest", v: F.inr(a.totalInterest), dot: "mari" },
        { k: "Total payment", v: F.inr(a.totalPaid) }
      ],
      donut: [{ v: v.amount, cls: "ink" }, { v: a.totalInterest, cls: "mari" }],
      insight: insight,
      shareText: kind + " EMI: " + F.inr(a.emi) + " a month for " + F.years(n),
      chart: {
        kind: "bars", stacked: true, aria: "Principal and interest paid each year", labels: rows.map(function (r) { return "Y" + r.y; }),
        series: [{ name: "Principal paid", cls: "ink", values: rows.map(function (r) { return r.prin; }) }, { name: "Interest paid", cls: "mari", values: rows.map(function (r) { return r.int; }) }],
        tip: function (i) { var r = rows[i]; return tipRows("Year " + r.y, [["ink", "Principal", r.prin], ["mari", "Interest", r.int]]) + "<br><span>Balance left: " + F.inr(r.bal) + "</span>"; }
      },
      table: {
        head: ["Year / month", "Principal", "Interest", "Total paid", "Balance"],
        rows: rows.map(function (r) { return { cells: ["Year " + r.y, F.inr(r.prin), F.inr(r.int), F.inr(r.prin + r.int), F.inr(r.bal)], sub: r.sub }; })
      }
    };
  }
  C.emi = { compute: function (v) { return loanResult(v, v.kind || "Loan"); } };

  C.prepay = {
    compute: function (v) {
      var n = Math.round(v.tenure * 12);
      var base = amortise(v.amount, v.rate, n);
      var pre = amortise(v.amount, v.rate, n, { lump: v.lump, lumpMonth: Math.max(1, Math.round(v.after)), extraMonthly: v.monthly, mode: v.mode });
      var saved = Math.max(0, base.totalInterest - pre.totalInterest);
      var len = Math.max(base.months.length, pre.months.length), labels = [], b1 = [], b2 = [];
      for (var y = 0; y <= Math.ceil(len / 12); y++) {
        labels.push("Y" + y);
        var k = y * 12;
        b1.push(y === 0 ? v.amount : (base.months[k - 1] || { bal: 0 }).bal);
        b2.push(y === 0 ? v.amount : (pre.months[k - 1] || { bal: 0 }).bal);
      }
      var modeTxt = v.mode === "emi"
        ? "Your EMI drops from <b>" + F.inr(base.emi) + "</b> to <b>" + F.inr(pre.lastEmi) + "</b> and the loan still ends on time."
        : "Your loan ends <b>" + F.years(Math.max(0, base.tenure - pre.tenure)) + "</b> early, in " + F.years(pre.tenure) + " instead of " + F.years(base.tenure) + ".";
      var rows = yearlyRows(pre);
      return {
        big: saved, bigLabel: "Interest you save",
        stats: [
          { k: "Interest without prepaying", v: F.inr(base.totalInterest), dot: "mari" },
          { k: "Interest with prepaying", v: F.inr(pre.totalInterest), dot: "leaf" },
          { k: v.mode === "emi" ? "New EMI" : "New tenure", v: v.mode === "emi" ? F.inr(pre.lastEmi) : F.years(pre.tenure) }
        ],
        donut: [{ v: pre.totalInterest, cls: "leaf" }, { v: saved, cls: "mari" }],
        insight: modeTxt + " Every rupee you prepay early in the loan saves more, because interest is charged on the outstanding balance. Floating-rate loans to individuals carry no prepayment penalty under RBI rules.",
        shareText: "Prepaying my loan saves " + F.inr(saved) + " in interest",
        chart: {
          kind: "lines", aria: "Outstanding loan balance with and without prepayment", labels: labels,
          series: [{ name: "Balance without prepaying", cls: "mari", values: b1 }, { name: "Balance with prepaying", cls: "leaf", values: b2 }],
          tip: function (i) { return tipRows("After year " + i, [["mari", "Without", b1[i]], ["leaf", "With", b2[i]]]); }
        },
        table: {
          head: ["Year / month", "Principal + prepaid", "Interest", "Total paid", "Balance"],
          rows: rows.map(function (r) { return { cells: ["Year " + r.y, F.inr(r.prin), F.inr(r.int), F.inr(r.prin + r.int), F.inr(r.bal)], sub: r.sub }; })
        }
      };
    }
  };

  /* ---------- Deposits ---------- */
  var FREQ = { monthly: 12, quarterly: 4, half: 2, yearly: 1 };
  /* FD with interest paid every month. Banks work out the interest for the quarter and pay it monthly at a
     discounted value: yearly rate / (1 + yearly rate / 1200), then a twelfth of that on the deposit. */
  function fdMonthly(v) {
    var n = Math.round(v.years * 12 + v.months), disc = v.rate / (1 + v.rate / 1200);
    var pay = v.amount * disc / 1200, total = pay * n, plain = v.amount * v.rate / 1200;
    var left = v.amount * (Math.pow(1 + v.rate / 400, n / 3) - 1), yearly = [];
    for (var y = 1; y <= Math.max(1, Math.ceil(n / 12)); y++) { var m = Math.min(y * 12, n); yearly.push({ y: y, m: m - (y - 1) * 12, got: pay * m }); }
    return {
      big: pay, bigLabel: "Interest you get every month",
      stats: [{ k: "Deposit, returned at the end", v: F.inr(v.amount), dot: "ink" }, { k: "Total interest in " + F.years(n), v: F.inr(total), dot: "mari" }, { k: "Yearly rate when paid monthly", v: F.pct(disc) }],
      donut: [{ v: v.amount, cls: "ink" }, { v: total, cls: "mari" }],
      insight: n < 1 ? "Choose a tenure of at least 1 month." :
        "Banks work out interest for the quarter and pay it monthly at a slightly discounted value, so you get <b>" + F.inr(pay) + "</b> a month, not " + F.inr(plain) + " (the yearly interest divided by 12). " +
        "If you left the interest in the FD, you would earn <b>" + F.inr(left) + "</b> in all instead of " + F.inr(total) + ". " +
        "FD interest is taxed at your slab rate" + (pay * 12 > 50000 && n >= 12 ? ", and at about " + F.short(pay * 12) + " a year the bank will deduct TDS unless you submit Form 15G/15H where eligible." : "."),
      shareText: "FD monthly interest: " + F.inr(pay) + " on " + F.inr(v.amount),
      chart: {
        kind: "area", aria: "FD deposit and interest received by year", labels: yearly.map(function (x) { return "Y" + x.y; }),
        series: [{ name: "Deposit plus interest received", cls: "mari", values: yearly.map(function (x) { return v.amount + x.got; }) }, { name: "Deposit", cls: "ink", values: yearly.map(function () { return v.amount; }) }],
        tip: function (i) { var x = yearly[i]; return tipRows("Year " + x.y, [["ink", "Deposit", v.amount], ["mari", "Interest received", x.got]]); }
      },
      table: { head: ["Year", "Every month", "In the year", "Received so far"], rows: yearly.map(function (x) { return { cells: [x.y, F.inr(pay), F.inr(pay * x.m), F.inr(x.got)] }; }) }
    };
  }
  C.fd = {
    prepare: function (v, fields) { fields.freq.el.style.display = v.show === "monthly" ? "none" : ""; },
    compute: function (v) {
      if (v.show === "monthly") return fdMonthly(v);
      var t = v.years + v.months / 12, r = v.rate / 100, val, yearly = [];
      var growth = function (tt) { return v.freq === "simple" ? v.amount * (1 + r * tt) : v.amount * Math.pow(1 + r / FREQ[v.freq], FREQ[v.freq] * tt); };
      val = growth(t);
      var steps = Math.max(1, Math.ceil(t));
      for (var y = 1; y <= steps; y++) { var tt = Math.min(y, t); yearly.push({ y: y, t: tt, val: growth(tt) }); }
      var gain = val - v.amount;
      var eff = v.freq === "simple" ? r * 100 : (Math.pow(1 + r / FREQ[v.freq], FREQ[v.freq]) - 1) * 100;
      var tds = gain / Math.max(1, Math.ceil(t));
      return {
        big: val, bigLabel: "Maturity amount after " + F.years(Math.round(t * 12)),
        stats: [{ k: "Deposit", v: F.inr(v.amount), dot: "ink" }, { k: "Interest earned", v: F.inr(gain), dot: "mari" }, { k: "Effective yearly rate", v: F.pct(eff) }],
        donut: [{ v: v.amount, cls: "ink" }, { v: gain, cls: "mari" }],
        insight: (v.freq === "simple" ? "With interest paid out instead of reinvested, you receive about <b>" + F.inr(v.amount * r / 4) + "</b> every quarter. " : "Because interest is added back " + ({ monthly: "every month", quarterly: "every quarter", half: "every six months", yearly: "every year" })[v.freq] + ", your " + v.rate + "% rate works like <b>" + F.pct(eff) + "</b> a year. ") +
          "FD interest is taxed at your slab rate" + (tds > 50000 ? ", and at about " + F.short(tds) + " a year the bank will deduct TDS unless you submit Form 15G/15H where eligible." : "."),
        shareText: "FD maturity: " + F.inr(val),
        chart: {
          kind: "area", aria: "FD value by year", labels: yearly.map(function (x) { return "Y" + x.y; }),
          series: [{ name: "FD value", cls: "mari", values: yearly.map(function (x) { return x.val; }) }, { name: "Deposit", cls: "ink", values: yearly.map(function () { return v.amount; }) }],
          tip: function (i) { var x = yearly[i]; return tipRows("Year " + x.y, [["ink", "Deposit", v.amount], ["mari", "Value", x.val]]); }
        },
        table: { head: ["Year", "Opening", "Interest", "Closing"], rows: yearly.map(function (x, i) { var o = i ? yearly[i - 1].val : v.amount; return { cells: [x.y, F.inr(o), F.inr(x.val - o), F.inr(x.val)] }; }) }
      };
    }
  };

  C.rd = {
    compute: function (v) {
      var n = Math.round(v.months), q = v.rate / 400, val = 0, pts = [];
      /* banks compound RD quarterly: each instalment grows for the months it stays */
      var valueAt = function (m) { var s = 0; for (var k = 1; k <= m; k++) s += v.amount * Math.pow(1 + q, (m - k + 1) / 3); return s; };
      val = valueAt(n);
      var byYear = n > 36;
      for (var m = byYear ? 12 : 3; m <= n; m += byYear ? 12 : 3) pts.push({ m: m, inv: v.amount * m, val: valueAt(m) });
      if (!pts.length || pts[pts.length - 1].m !== n) pts.push({ m: n, inv: v.amount * n, val: val });
      var inv = v.amount * n, gain = val - inv;
      return {
        big: val, bigLabel: "Maturity amount after " + F.years(n),
        stats: [{ k: "Total deposited", v: F.inr(inv), dot: "ink" }, { k: "Interest earned", v: F.inr(gain), dot: "mari" }],
        donut: [{ v: inv, cls: "ink" }, { v: gain, cls: "mari" }],
        insight: "Saving <b>" + F.inr(v.amount) + "</b> every month builds <b>" + F.short(val) + "</b>. Your first instalment earns interest for the full " + F.years(n) + " while the last one earns for only a month, so the overall return looks lower than the headline rate. A SIP in a debt or hybrid fund is the market-linked alternative.",
        shareText: "RD maturity: " + F.inr(val),
        chart: {
          kind: "area", aria: "RD value over time", labels: pts.map(function (p) { return byYear ? "Y" + p.m / 12 : "M" + p.m; }),
          series: [{ name: "RD value", cls: "mari", values: pts.map(function (p) { return p.val; }) }, { name: "Deposited", cls: "ink", values: pts.map(function (p) { return p.inv; }) }],
          tip: function (i) { var p = pts[i]; return tipRows("After " + F.years(p.m), [["ink", "Deposited", p.inv], ["mari", "Value", p.val]]); }
        },
        table: { head: ["After", "Deposited", "Interest", "Value"], rows: pts.map(function (p) { return { cells: [F.years(p.m), F.inr(p.inv), F.inr(p.val - p.inv), F.inr(p.val)] }; }) }
      };
    }
  };

  C.ppf = {
    compute: function (v) {
      var r = v.rate / 100, bal = 0, inv = 0, rows = [], years = +v.years;
      for (var y = 1; y <= years; y++) {
        var open = bal; bal = (bal + v.amount) * (1 + r); inv += v.amount;
        rows.push({ y: y, open: open, dep: v.amount, int: bal - open - v.amount, close: bal, inv: inv });
      }
      var gain = bal - inv;
      return {
        big: bal, bigLabel: "Maturity value after " + years + " years",
        stats: [{ k: "Total invested", v: F.inr(inv), dot: "ink" }, { k: "Interest earned", v: F.inr(gain), dot: "mari" }],
        donut: [{ v: inv, cls: "ink" }, { v: gain, cls: "mari" }],
        insight: "The whole <b>" + F.short(bal) + "</b> is tax-free at maturity. " + (v.amount >= 150000 ? "You're at the ₹1.5 lakh yearly limit. " : "You can invest up to ₹1.5 lakh a year; topping up to the limit would grow this to <b>" + F.short(150000 * ((Math.pow(1 + r, years) - 1) / r) * (1 + r)) + "</b>. ") + "Deposit before the 5th of April each year to earn interest for the full year.",
        shareText: "PPF maturity: " + F.inr(bal),
        chart: {
          kind: "area", aria: "PPF balance by year", labels: rows.map(function (x) { return "Y" + x.y; }),
          series: [{ name: "PPF balance", cls: "mari", values: rows.map(function (x) { return x.close; }) }, { name: "Invested", cls: "ink", values: rows.map(function (x) { return x.inv; }) }],
          tip: function (i) { var x = rows[i]; return tipRows("Year " + x.y, [["ink", "Invested", x.inv], ["mari", "Balance", x.close]]); }
        },
        table: { head: ["Year", "Opening", "Deposit", "Interest", "Closing"], rows: rows.map(function (x) { return { cells: [x.y, F.inr(x.open), F.inr(x.dep), F.inr(x.int), F.inr(x.close)] }; }) }
      };
    }
  };

  /* ---------- Sukanya Samriddhi Yojana ----------
     Deposits for 15 years from opening, maturity 21 years from opening. Interest compounds yearly;
     like PPF we assume each yearly deposit is made by the 5th of April so it earns the full year.
     Monthly deposits are assumed paid by the 5th of each month from April: the first earns 12 months of
     interest that year and the last earns 1, so together they earn 78/12 = 6.5 months' deposits x the yearly rate. */
  var SSY_MAX = 150000, ssyState = null;
  function ssyFreq(fields, monthly) {
    // Same deposit field for both; only its label, limits and hint change.
    var f = fields.amount.el;
    f.dataset.hint = monthly ? "Up to ₹12,500 a month, which is ₹1.5 lakh a year" : "₹250 to ₹1.5 lakh each financial year";
    f.querySelector("label").textContent = monthly ? "Monthly deposit" : "Yearly deposit";
    f.querySelector("input[type=range]").setAttribute("aria-label", monthly ? "Monthly deposit" : "Yearly deposit");
    fields.amount.setBounds(250, monthly ? SSY_MAX / 12 : SSY_MAX);
  }
  C.ssy = {
    init: function (fields) {
      // Links shared before the monthly option existed carry an amount but no freq: those are yearly.
      var q = new URLSearchParams(location.search);
      if (q.has("amount") && !q.has("freq")) fields.freq.set("yearly", true);
      ssyState = { freq: fields.freq.get() };
      ssyFreq(fields, ssyState.freq === "monthly");
      // Reset goes back to the monthly default, so it must not be read as a switch from yearly.
      var reset = document.querySelector("[data-act=reset]");
      if (reset) reset.addEventListener("click", function () { ssyFreq(fields, true); ssyState = { freq: "monthly" }; });
    },
    prepare: function (v, fields) {
      if (v.freq === ssyState.freq) return;
      // Switched: carry the same yearly amount across, and give back the exact figure on switching back.
      var from = v.amount, monthly = v.freq === "monthly", to;
      if (ssyState.now === from) to = ssyState.was;
      else to = monthly ? Math.max(250, Math.round(from / 12 / 50) * 50) : from * 12;
      ssyFreq(fields, monthly);
      fields.amount.set(Math.min(monthly ? SSY_MAX / 12 : SSY_MAX, to), true);
      ssyState = { freq: v.freq, now: fields.amount.get(), was: from };
      v.amount = fields.amount.get();
    },
    compute: function (v) {
      var monthly = v.freq === "monthly", yearly = monthly ? v.amount * 12 : v.amount;
      var r = v.rate / 100, bal = 0, inv = 0, rows = [], age = Math.round(v.age), start = new Date().getFullYear();
      for (var y = 1; y <= 21; y++) {
        var open = bal, dep = y <= 15 ? yearly : 0;
        bal = open * (1 + r) + dep * (1 + (monthly ? r * 6.5 / 12 : r)); inv += dep;
        rows.push({ y: y, age: age + y, cal: start + y, open: open, dep: dep, int: bal - open - dep, close: bal, inv: inv });
      }
      var gain = bal - inv;
      // From 18 she can withdraw up to 50% of the balance at the end of the previous year, for higher education.
      var at18 = rows[Math.max(0, 18 - age - 1)];
      var full = 150000 * (Math.pow(1 + r, 15) - 1) / r * (1 + r) * Math.pow(1 + r, 6);
      var limit = full / (1 + r) * (1 + r * 6.5 / 12); // the full limit paid as ₹12,500 a month
      return {
        big: bal, bigLabel: "Maturity value after 21 years",
        stats: [
          { k: "Total deposited", v: F.inr(inv), dot: "ink" },
          { k: "Interest earned", v: F.inr(gain), dot: "mari" },
          { k: "Matures in", v: String(start + 21) + " (age " + (age + 21) + ")" }
        ],
        donut: [{ v: inv, cls: "ink" }, { v: gain, cls: "mari" }],
        insight: "You deposit for 15 years and the account keeps earning for 6 more, so " + Math.round(pctOf(gain, bal)) + "% of the <b>" + F.short(bal) + "</b> is interest, all of it tax-free. " +
          "When she turns 18 the balance is about <b>" + F.short(at18.close) + "</b>, and up to half of it, <b>" + F.short(at18.close / 2) + "</b>, can be withdrawn for her higher education. " +
          (monthly
            ? (yearly >= SSY_MAX ? "You're at the limit of ₹12,500 a month (₹1.5 lakh a year)." : "Depositing the full ₹12,500 a month would grow it to <b>" + F.short(limit) + "</b>.") + " Pay by the 5th of each month so that month's deposit earns interest."
            : (v.amount >= 150000 ? "You're at the ₹1.5 lakh yearly limit." : "Depositing the full ₹1.5 lakh a year would grow it to <b>" + F.short(full) + "</b>.")),
        shareText: "Sukanya Samriddhi maturity: " + F.inr(bal) + " in " + (start + 21),
        chart: {
          kind: "area", aria: "SSY balance by daughter's age", labels: rows.map(function (x) { return "Age " + x.age; }),
          series: [{ name: "SSY balance", cls: "mari", values: rows.map(function (x) { return x.close; }) }, { name: "Deposited", cls: "ink", values: rows.map(function (x) { return x.inv; }) }],
          tip: function (i) { var x = rows[i]; return tipRows("Year " + x.y + " · she's " + x.age, [["ink", "Deposited", x.inv], ["mari", "Balance", x.close]]); }
        },
        table: {
          head: ["Year", "Her age", "Deposit", "Interest", "Balance"],
          rows: rows.map(function (x) { return { cells: [x.y + " (" + x.cal + ")", x.age, x.dep ? F.inr(x.dep) : "—", F.inr(x.int), F.inr(x.close)] }; })
        }
      };
    }
  };

  /* ---------- SWP (systematic withdrawal plan) ----------
     Monthly: the balance earns a month's return, then the withdrawal is paid out. */
  C.swp = {
    compute: function (v) {
      var i = v.rate / 1200, n = Math.round(v.years * 12), bal = v.amount, w = v.withdraw, out = 0, rows = [], ranOut = 0;
      var yr = null;
      for (var m = 1; m <= n; m++) {
        if (m > 1 && (m - 1) % 12 === 0) w = w * (1 + v.step / 100);
        if (!yr) yr = { y: Math.ceil(m / 12), open: bal, wd: 0, ret: 0, w: w };
        var ret = bal * i; bal += ret; yr.ret += ret;
        var take = Math.min(w, bal); bal -= take; out += take; yr.wd += take;
        if (bal < 0.5 && !ranOut) { ranOut = m; bal = 0; }
        if (m % 12 === 0 || m === n || ranOut) { yr.close = bal; yr.out = out; rows.push(yr); yr = null; }
        if (ranOut) break;
      }
      var sustain = v.amount * i;                                        // keeps the corpus intact
      var maxFlat = i ? v.amount * i / (1 - Math.pow(1 + i, -n)) : v.amount / n; // uses it all up in exactly n months
      var dur = function (k) { var y = Math.floor(k / 12), mo = k % 12; return (y ? y + (y === 1 ? " year" : " years") : "") + (y && mo ? " " : "") + (mo ? mo + (mo === 1 ? " month" : " months") : ""); };
      var insight;
      if (ranOut) {
        insight = "<b>The money runs out after " + dur(ranOut) + "</b>, before the " + v.years + " years you planned. To last the full period at " + v.rate + "%, a flat withdrawal of about <b>" + F.inr(maxFlat) + "</b> a month is the most it can pay.";
      } else {
        insight = "After " + v.years + " years you've taken out <b>" + F.short(out) + "</b> and <b>" + F.short(bal) + "</b> is still invested. " +
          (bal >= v.amount ? "Your withdrawals are within what the money earns, so the original amount stays intact." :
            "To keep the original " + F.short(v.amount) + " intact, withdraw no more than about <b>" + F.inr(sustain) + "</b> a month.") +
          (v.step ? "" : " Prices rise over time, so a flat withdrawal buys less each year; try raising it 5% a year to see the effect.");
      }
      var labels = rows.map(function (x) { return "Y" + x.y; });
      return {
        big: bal, bigLabel: ranOut ? "Runs out after " + dur(ranOut) : "Balance left after " + v.years + (v.years == 1 ? " year" : " years"),
        stats: [
          { k: "Total withdrawn", v: F.inr(out), dot: "mari" },
          { k: "Invested", v: F.inr(v.amount), dot: "ink" },
          { k: "Returns earned", v: F.inr(out + bal - v.amount) }
        ],
        donut: [{ v: bal, cls: "ink" }, { v: out, cls: "mari" }],
        insight: insight,
        shareText: ranOut ? "SWP: " + F.inr(v.withdraw) + "/month lasts " + dur(ranOut) : "SWP: " + F.inr(bal) + " left after " + v.years + " years of " + F.inr(v.withdraw) + "/month",
        chart: {
          kind: "area", aria: "Balance and total withdrawn by year", labels: labels,
          series: [{ name: "Total withdrawn", cls: "mari", values: rows.map(function (x) { return x.out; }) }, { name: "Balance", cls: "ink", values: rows.map(function (x) { return x.close; }) }],
          tip: function (k) { var x = rows[k]; return tipRows("End of year " + x.y, [["ink", "Balance", x.close], ["mari", "Withdrawn so far", x.out]]); }
        },
        table: {
          head: ["Year", "Monthly withdrawal", "Opening balance", "Returns", "Withdrawn", "Closing balance"],
          rows: rows.map(function (x) { return { cells: [x.y, F.inr(x.w), F.inr(x.open), F.inr(x.ret), F.inr(x.wd), F.inr(x.close)] }; })
        }
      };
    }
  };

  /* ---------- Income tax (FY 2026-27, resident individual) ---------- */
  var NEW_SLABS = [[400000, 0], [800000, 5], [1200000, 10], [1600000, 15], [2000000, 20], [2400000, 25], [Infinity, 30]];
  function oldSlabs(age) {
    var ex = age === "80" ? 500000 : age === "60" ? 300000 : 250000;
    return age === "80" ? [[ex, 0], [1000000, 20], [Infinity, 30]] : [[ex, 0], [500000, 5], [1000000, 20], [Infinity, 30]];
  }
  function slabTax(inc, slabs) {
    var tax = 0, prev = 0, parts = [];
    for (var k = 0; k < slabs.length; k++) {
      var top = slabs[k][0], rate = slabs[k][1];
      if (inc > prev) { var amt = Math.min(inc, top) - prev, t = amt * rate / 100; tax += t; parts.push({ from: prev, to: Math.min(inc, top), rate: rate, tax: t }); }
      prev = top;
    }
    return { tax: tax, parts: parts };
  }
  function surcharge(inc, slabs, regime) {
    var bands = [[50000000, 37], [20000000, 25], [10000000, 15], [5000000, 10]];
    if (regime === "new") bands = bands.slice(1);
    var base = slabTax(inc, slabs).tax;
    for (var k = 0; k < bands.length; k++) {
      var T = bands[k][0];
      if (inc > T) {
        var withS = base * (1 + bands[k][1] / 100);
        // marginal relief: extra tax+surcharge above the threshold can't exceed the extra income
        var atT = slabTax(T, slabs).tax, lower = k + 1 < bands.length ? bands[k + 1][1] : 0;
        var capAtT = atT * (1 + lower / 100) + (inc - T);
        return Math.max(0, Math.min(withS, capAtT) - base);
      }
    }
    return 0;
  }
  function regimeTax(v, regime) {
    var gross = v.salary + v.other;
    var std = v.salaried ? Math.min(v.salary, regime === "new" ? 75000 : 50000) : 0;
    var ded = v.empnps;
    if (regime === "old") ded += Math.min(v.c80, 150000) + Math.min(v.d80, 100000) + v.hra + Math.min(v.hl, 200000) + Math.min(v.nps, 50000) + v.otherded;
    var taxable = Math.max(0, gross - std - ded);
    var slabs = regime === "new" ? NEW_SLABS : oldSlabs(v.age);
    var st = slabTax(taxable, slabs), tax = st.tax, rebate = 0;
    if (regime === "new") {
      if (taxable <= 1200000) rebate = Math.min(tax, 60000);
      else if (tax > taxable - 1200000) rebate = tax - (taxable - 1200000); // marginal relief just above ₹12 lakh
    } else if (taxable <= 500000) rebate = Math.min(tax, 12500);
    var after = tax - rebate, sc = after > 0 ? surcharge(taxable, slabs, regime) : 0;
    var cess = (after + sc) * 0.04, total = Math.round(after + sc + cess);
    return { gross: gross, std: std, ded: ded, taxable: taxable, slab: tax, rebate: rebate, sc: sc, cess: cess, total: total, parts: st.parts };
  }
  C.tax = {
    compute: function (v) {
      var n = regimeTax(v, "new"), o = regimeTax(v, "old");
      var best = n.total <= o.total ? "new" : "old", b = best === "new" ? n : o, diff = Math.abs(n.total - o.total);
      var gross = v.salary + v.other;
      var line = function (k, a, c) { return { cells: [k, a, c] }; };
      var insight = (diff < 1 ? "Both regimes give the same tax. The new regime needs no proof of investments, so it's simpler." :
        "The <b>" + best + " regime</b> saves you <b>" + F.inr(diff) + "</b> this year. ") +
        " Your tax is <b>" + F.pct(pctOf(b.total, gross), 1) + "</b> of your income, about <b>" + F.inr(b.total / 12) + "</b> a month." +
        (best === "new" && o.total > n.total ? " To make the old regime worth it, your deductions would need to be much higher." : "") +
        (n.taxable <= 1200000 && n.taxable > 0 ? " Under the new regime, taxable income up to ₹12 lakh pays no tax because of the rebate." : "");
      var slabRows = b.parts.filter(function (p) { return p.to > p.from; }).map(function (p) { return { cells: [F.inr(p.from) + " – " + (isFinite(p.to) ? F.inr(p.to) : "above"), p.rate + "%", F.inr(p.tax), ""] }; });
      return {
        big: b.total, bigLabel: "Tax payable under the " + best + " regime",
        stats: [
          { k: "New regime", v: F.inr(n.total), dot: best === "new" ? "leaf" : "mari" },
          { k: "Old regime", v: F.inr(o.total), dot: best === "old" ? "leaf" : "mari" },
          { k: "You save", v: F.inr(diff) }
        ],
        donut: [{ v: Math.max(0, gross - b.total), cls: "ink" }, { v: b.total, cls: "mari" }],
        insight: insight,
        shareText: "My tax for FY 2026-27: " + F.inr(b.total) + " (" + best + " regime)",
        chart: {
          kind: "bars", stacked: true, aria: "Tax under new and old regime", labels: ["New regime", "Old regime"],
          series: [{ name: "Tax on slabs after rebate", cls: "ink", values: [n.slab - n.rebate + n.sc, o.slab - o.rebate + o.sc] }, { name: "Health & education cess", cls: "mari", values: [n.cess, o.cess] }],
          tip: function (i) { var x = i ? o : n; return tipRows(i ? "Old regime" : "New regime", [["ink", "Tax + surcharge", x.slab - x.rebate + x.sc], ["mari", "Cess", x.cess]]); }
        },
        table: {
          head: ["", "New regime", "Old regime"],
          rows: [
            line("Gross income", F.inr(n.gross), F.inr(o.gross)),
            line("Standard deduction", "− " + F.inr(n.std), "− " + F.inr(o.std)),
            line("Other deductions", "− " + F.inr(n.ded), "− " + F.inr(o.ded)),
            line("<b>Taxable income</b>", "<b>" + F.inr(n.taxable) + "</b>", "<b>" + F.inr(o.taxable) + "</b>"),
            line("Tax as per slabs", F.inr(n.slab), F.inr(o.slab)),
            line("Rebate", "− " + F.inr(n.rebate), "− " + F.inr(o.rebate)),
            line("Surcharge", F.inr(n.sc), F.inr(o.sc)),
            line("Cess (4%)", F.inr(n.cess), F.inr(o.cess)),
            line("<b>Total tax</b>", "<b>" + F.inr(n.total) + "</b>", "<b>" + F.inr(o.total) + "</b>")
          ].concat([{ cells: ["<b>Slab-wise, " + best + " regime</b>", "", ""] }]).concat(slabRows.map(function (r) { return { cells: [r.cells[0] + " at " + r.cells[1], best === "new" ? r.cells[2] : "", best === "old" ? r.cells[2] : ""] }; }))
        }
      };
    }
  };

  /* ---------- EPF ---------- */
  var EPF_CEILING = 25000; // statutory wage ceiling from 17 Sep 2026
  C.epf = {
    compute: function (v) {
      var years = Math.max(1, Math.round(v.retire - v.age)), bal = v.balance, basic = v.basic, r = v.rate / 1200;
      var own = 0, emp = 0, rows = [], startBal = v.balance;
      for (var y = 1; y <= years; y++) {
        var open = bal, yi = 0, yo = 0, ye = 0;
        var eps = 0.0833 * Math.min(basic, EPF_CEILING);
        var empTotal = 0.12 * (v.full ? basic : Math.min(basic, EPF_CEILING));
        var empEpf = Math.max(0, empTotal - eps), ownM = basic * v.share / 100;
        for (var m = 0; m < 12; m++) { bal += ownM + empEpf; yo += ownM; ye += empEpf; yi += bal * r; }
        bal += yi; own += yo; emp += ye;
        rows.push({ age: v.age + y, basic: basic, own: yo, emp: ye, int: yi, close: bal });
        basic = basic * (1 + v.hike / 100);
      }
      var interest = bal - startBal - own - emp;
      return {
        big: bal, bigLabel: "EPF balance at age " + (v.age + years),
        stats: [
          { k: "Your contributions", v: F.inr(own), dot: "ink" },
          { k: "Employer's share", v: F.inr(emp), dot: "leaf" },
          { k: "Interest earned", v: F.inr(interest), dot: "mari" }
        ],
        donut: [{ v: own + startBal, cls: "ink" }, { v: emp, cls: "leaf" }, { v: interest, cls: "mari" }],
        insight: "Interest makes up <b>" + Math.round(pctOf(interest, bal)) + "%</b> of your final balance. Only part of your employer's 12% reaches EPF: up to <b>" + F.inr(0.0833 * EPF_CEILING) + "</b> a month goes to the pension scheme (EPS) instead, which isn't included here. " +
          (v.share > 12 ? "Your extra voluntary contribution (VPF) earns the same rate. " : "Adding a voluntary contribution (VPF) earns the same tax-free rate. ") +
          "Interest on your own contributions above ₹2.5 lakh a year is taxable.",
        shareText: "My EPF at retirement: " + F.inr(bal),
        chart: {
          kind: "area", aria: "EPF balance by age", labels: rows.map(function (x) { return String(x.age); }),
          series: [{ name: "EPF balance", cls: "mari", values: rows.map(function (x) { return x.close; }) }],
          tip: function (i) { var x = rows[i]; return tipRows("Age " + x.age, [["mari", "Balance", x.close]]); }
        },
        table: { head: ["Age", "Monthly basic + DA", "You paid", "Employer paid", "Interest", "Balance"], rows: rows.map(function (x) { return { cells: [x.age, F.inr(x.basic), F.inr(x.own), F.inr(x.emp), F.inr(x.int), F.inr(x.close)] }; }) }
      };
    }
  };

  /* ---------- In hand salary (CTC to monthly pay, FY 2026-27) ---------- */
  var ESI_CEILING = 21000, GRATUITY = 15 / 26 / 12; // yearly gratuity cost as a share of yearly wages (4.81%)
  // Professional tax for a full year, from the monthly gross salary. Checked 2 January 2027.
  function profTax(state, g, own) {
    switch (state) {
      case "ap": case "tg": return g <= 15000 ? 0 : g <= 20000 ? 1800 : 2400;
      case "gj": return g < 12000 ? 0 : 2400;
      case "ka": return g < 25000 ? 0 : 2500; // ₹200, and ₹300 in February
      case "mp": return g * 12 <= 225000 ? 0 : g * 12 <= 300000 ? 1500 : g * 12 <= 400000 ? 2000 : 2500;
      case "mh": return g <= 7500 ? 0 : g <= 10000 ? 2100 : 2500; // ₹200, and ₹300 in February
      case "mhw": return g <= 25000 ? 0 : 2500;
      case "tn": var h = g * 6; return 2 * (h <= 21000 ? 0 : h <= 30000 ? 180 : h <= 45000 ? 425 : h <= 60000 ? 930 : h <= 75000 ? 1025 : 1250);
      case "wb": return 12 * (g <= 20000 ? 0 : g <= 30000 ? 100 : g <= 50000 ? 140 : g <= 100000 ? 170 : 208); // slabs from 1 October 2026
      case "own": return Math.min(own, 2500);
      default: return 0;
    }
  }
  function inHand(v) {
    var bonus = Math.min(v.bonus, v.ctc), noncash = Math.min(v.noncash, v.ctc - bonus), fixed = v.ctc - bonus - noncash;
    var basic = (v.ctc - bonus) * v.basic / 100, gr = v.gratuity ? GRATUITY : 0;
    basic = Math.min(basic, fixed * 0.8);
    // Labour codes: PF wages are at least half of pay, where pay leaves out gratuity and ESI
    var floor = function (esi) { return 0.5 * fixed / (1 + 0.5 * (gr + (esi ? 0.0325 : 0))); };
    var wages = Math.max(basic, floor(v.esi)), esiOn = v.esi && wages / 12 <= ESI_CEILING;
    if (!esiOn) wages = Math.max(basic, floor(false));
    var w = wages / 12, up = function (x) { return Math.ceil(x - 1e-9); };
    var pfWage = v.pf === "none" ? 0 : v.pf === "cap" ? Math.min(w, EPF_CEILING) : w;
    var pf = Math.round(0.12 * pfWage + 1e-9) * 12, grat = wages * gr;
    var esiEr = esiOn ? up(w * 0.0325) * 12 : 0, esiEe = esiOn ? up(w * 0.0075) * 12 : 0;
    var gross = Math.max(0, fixed - pf - grat - esiEr), pt = profTax(v.state, gross / 12, v.ptown);
    var taxFor = function (regime, withBonus) {
      // the employer's PF share above ₹7.5 lakh a year is taxed as salary
      return regimeTax({ salary: gross + (withBonus ? bonus : 0) + Math.max(0, pf - 750000), other: 0, salaried: true, age: "below", empnps: 0,
        c80: Math.min(150000, pf + v.c80), d80: 0, hra: v.hra, hl: 0, nps: 0, otherded: v.otherded + pt }, regime).total;
    };
    var other = v.regime === "new" ? "old" : "new", tax = taxFor(v.regime, false);
    var net = gross - pf - esiEe - pt - tax;
    return { bonus: bonus, noncash: noncash, basic: basic, wages: wages, pf: pf, grat: grat, esiEr: esiEr, esiEe: esiEe, gross: gross, pt: pt, tax: tax, net: net,
      bonusNet: bonus - (taxFor(v.regime, true) - tax), taxAll: taxFor(v.regime, true), otherAll: taxFor(other, true), other: other };
  }
  C.inhand = {
    compute: function (v) {
      var x = inHand(v), at = [300000, 500000, 800000, 1000000, 1200000, 1500000, 2000000, 2500000, 3000000];
      if (v.ctc > 3000000) at = [0.4, 0.6, 0.8, 1, 1.2, 1.5].map(function (m) { return v.ctc * m; });
      var near = at.map(function (c) { var k = c / v.ctc, u = {}; for (var n in v) u[n] = v[n]; u.ctc = c; u.bonus = v.bonus * k; u.noncash = v.noncash * k; return inHand(u); });
      var row = function (k, amt, sign, bold) { var b = function (t) { return bold ? "<b>" + t + "</b>" : t; }; return { cells: [b(k), b((amt ? sign : "") + F.inr(amt / 12)), b((amt ? sign : "") + F.inr(amt))] }; };
      var diff = x.taxAll - x.otherAll, rows = [row("CTC", v.ctc, "", true)];
      if (x.bonus) rows.push(row("Variable pay", x.bonus, "− "));
      if (x.pf) rows.push(row("Employer's PF", x.pf, "− "));
      if (x.grat) rows.push(row("Gratuity", x.grat, "− "));
      if (x.esiEr) rows.push(row("Employer's ESI", x.esiEr, "− "));
      if (x.noncash) rows.push(row("Other items not paid", x.noncash, "− "));
      rows.push(row("Gross salary", x.gross, "", true));
      if (x.pf) rows.push(row("Your PF", x.pf, "− "));
      if (x.esiEe) rows.push(row("Your ESI", x.esiEe, "− "));
      rows.push(row("Professional tax", x.pt, "− "), row("Income tax", x.tax, "− "), row("In hand", x.net, "", true));
      return {
        big: x.net / 12, bigLabel: "In hand salary a month",
        stats: [
          { k: "Gross salary a month", v: F.inr(x.gross / 12), dot: "ink" },
          { k: "In hand a year", v: F.inr(x.net), dot: "leaf" },
          { k: "Income tax a year", v: F.inr(x.taxAll), dot: "mari" }
        ].concat(x.bonus ? [{ k: "Variable pay after tax", v: F.inr(x.bonusNet) }] : []),
        donut: [{ v: Math.max(0, x.net + x.bonusNet), cls: "leaf" }, { v: 2 * x.pf + x.grat + x.noncash, cls: "ink" }, { v: x.taxAll + x.pt + x.esiEr + x.esiEe, cls: "mari" }],
        insight: "Your monthly pay adds up to about <b>" + Math.round(pctOf(x.net, v.ctc)) + "%</b> of your CTC over the year. " +
          (x.pf ? "<b>" + F.inr(2 * x.pf / 12) + "</b> a month goes to your PF, half from you and half from your employer. That's still your money. " : "") +
          (x.taxAll === 0 ? "There is no income tax at this salary. " : "") +
          (diff > 0 ? "The <b>" + x.other + " regime</b> would save you <b>" + F.inr(diff) + "</b> in tax this year. " : diff < 0 ? "The " + x.other + " regime would cost you " + F.inr(-diff) + " more in tax this year. " : "") +
          (x.wages > x.basic + 1 && v.pf !== "none" ? "Your basic is below half your pay, so PF is worked out on " + F.inr(x.wages / 12) + " a month under the labour codes" + (v.pf === "cap" && x.wages / 12 > EPF_CEILING ? ", limited to ₹25,000" : "") + ". " : "") +
          (v.pf === "none" && x.wages / 12 <= EPF_CEILING ? "PF is usually compulsory when basic pay is ₹25,000 a month or less. " : ""),
        shareText: "In hand salary on " + F.short(v.ctc) + " CTC: " + F.inr(x.net / 12) + " a month",
        chart: {
          kind: "bars", stacked: false, aria: "In hand salary a month at different CTCs", labels: at.map(function (c) { return F.short(c).replace("₹", "").replace(" lakh", "L").replace(" crore", "Cr").replace(/\.0+(?=[LC])/, ""); }),
          series: [{ name: "In hand a month, same settings", cls: "mari", values: near.map(function (n) { return n.net / 12; }) }],
          tip: function (i) { return tipRows(F.short(at[i]) + " CTC", [["mari", "In hand a month", near[i].net / 12], ["ink", "Tax a year", near[i].taxAll]]); }
        },
        table: { head: ["", "Monthly", "Yearly"], rows: rows }
      };
    }
  };

  /* ---------- NPS ---------- */
  C.nps = {
    compute: function (v) {
      var years = Math.max(1, Math.round(v.retire - v.age)), i = v.rate / 1200, bal = v.balance, inv = 0, cur = v.amount, rows = [];
      for (var y = 1; y <= years; y++) {
        for (var m = 0; m < 12; m++) { bal = (bal + cur) * (1 + i); inv += cur; }
        rows.push({ age: v.age + y, sip: cur, inv: inv, val: bal });
        cur = cur * (1 + v.step / 100);
      }
      var ann = bal * v.annuity / 100, lump = bal - ann, pension = ann * v.annrate / 1200;
      var gain = bal - inv - v.balance;
      return {
        big: bal, bigLabel: "NPS corpus at age " + (v.age + years),
        stats: [
          { k: "Lump sum (" + (100 - v.annuity) + "%)", v: F.inr(lump), dot: "mari" },
          { k: "Annuity (" + v.annuity + "%)", v: F.inr(ann), dot: "ink" },
          { k: "Monthly pension", v: F.inr(pension), dot: "leaf" }
        ],
        donut: [{ v: inv + v.balance, cls: "ink" }, { v: gain, cls: "mari" }],
        insight: "You invest <b>" + F.short(inv) + "</b> and it grows to <b>" + F.short(bal) + "</b>. The " + v.annuity + "% used for an annuity at " + v.annrate + "% pays about <b>" + F.inr(pension) + "</b> a month for life; in today's money that's roughly <b>" + F.inr(pension / Math.pow(1.06, years)) + "</b>. " +
          (v.annuity < 20 ? "Note: if your corpus is above ₹12 lakh, at least 20% must buy an annuity. " : "") +
          "Under the old regime, an extra ₹50,000 a year in NPS is deductible under 80CCD(1B).",
        shareText: "My NPS corpus at retirement: " + F.inr(bal),
        chart: {
          kind: "area", aria: "NPS corpus by age", labels: rows.map(function (x) { return String(x.age); }),
          series: [{ name: "Corpus", cls: "mari", values: rows.map(function (x) { return x.val; }) }, { name: "Invested", cls: "ink", values: rows.map(function (x) { return x.inv + v.balance; }) }],
          tip: function (i2) { var x = rows[i2]; return tipRows("Age " + x.age, [["ink", "Invested", x.inv + v.balance], ["mari", "Corpus", x.val]]); }
        },
        table: { head: ["Age", "Monthly contribution", "Invested so far", "Corpus"], rows: rows.map(function (x) { return { cells: [x.age, F.inr(x.sip), F.inr(x.inv + v.balance), F.inr(x.val)] }; }) }
      };
    }
  };

  /* ---------- Gratuity ---------- */
  C.gratuity = {
    compute: function (v) {
      var wages = v.basic, bumped = false;
      if (v.gross > 0 && v.basic < v.gross * 0.5) { wages = v.gross * 0.5; bumped = true; }
      var covered = v.covered === "yes";
      var yrs = v.years + (covered ? (v.months > 6 ? 1 : 0) : 0);
      var days = covered ? 26 : 30;
      var raw = wages * 15 / days * yrs, pay = Math.min(raw, 2000000);
      var eligible = v.kind === "fixed" ? (v.years + v.months / 12 >= 1) : (v.years + v.months / 12 >= 4.66);
      var rows = [], step = Math.max(1, Math.ceil(Math.max(yrs, 1) / 15));
      for (var y = step; y <= Math.max(yrs, 1) + 10; y += step) rows.push({ y: y, g: Math.min(wages * 15 / days * y, 2000000) });
      return {
        big: eligible ? pay : 0, bigLabel: eligible ? "Gratuity payable" : "Not yet eligible",
        stats: [
          { k: "Wages used", v: F.inr(wages) + "/mo", dot: "ink" },
          { k: "Years counted", v: String(yrs), dot: "mari" },
          { k: "Tax-free limit", v: "₹20 lakh" }
        ],
        donut: [{ v: Math.min(pay, 2000000), cls: "mari" }, { v: Math.max(0, 2000000 - pay), cls: "ink" }],
        insight: (eligible ? "" : "<b>You don't qualify yet.</b> " + (v.kind === "fixed" ? "Fixed-term employees need at least one year of service. " : "Permanent employees usually need five years of continuous service (death or disability excepted). ")) +
          "Gratuity = " + (covered ? "15/26" : "15/30") + " × monthly wages × " + yrs + " years. " +
          (bumped ? "Under the new labour codes, wages must be at least half your total pay, so your wages are taken as <b>" + F.inr(wages) + "</b> instead of " + F.inr(v.basic) + ". " : "") +
          (raw > 2000000 ? "Your formula amount of " + F.inr(raw) + " is above the ₹20 lakh cap. " : "") +
          "For private-sector employees, gratuity up to ₹20 lakh in a lifetime is tax-free.",
        shareText: "My gratuity: " + F.inr(eligible ? pay : 0),
        chart: {
          kind: "bars", stacked: false, aria: "Gratuity by years of service", labels: rows.map(function (x) { return x.y + "y"; }),
          series: [{ name: "Gratuity at current wages", cls: "mari", values: rows.map(function (x) { return x.g; }) }],
          tip: function (i) { var x = rows[i]; return tipRows(x.y + " years of service", [["mari", "Gratuity", x.g]]); }
        },
        table: { head: ["Years of service", "Gratuity at current wages"], rows: rows.map(function (x) { return { cells: [x.y + (x.y === 1 ? " year" : " years"), F.inr(x.g)] }; }) }
      };
    }
  };

  /* ---------- Retirement / FIRE ---------- */
  C.retire = {
    compute: function (v) {
      var toRet = Math.max(1, Math.round(v.retire - v.age)), inRet = Math.max(1, Math.round(v.life - v.retire));
      var g = v.infl / 100, r1 = v.pre / 100, r2 = v.post / 100;
      var annualAtRet = v.expense * 12 * Math.pow(1 + g, toRet);
      var corpus = Math.abs(r2 - g) < 1e-9 ? annualAtRet * inRet : annualAtRet * (1 - Math.pow((1 + g) / (1 + r2), inRet)) / (r2 - g) * (1 + r2);
      var i = r1 / 12, n = toRet * 12, k = ((Math.pow(1 + i, n) - 1) / i) * (1 + i);
      var fvSav = v.savings * Math.pow(1 + i, n), need = Math.max(0, corpus - fvSav);
      var sip = need / k;
      // life path
      var rows = [], bal = v.savings, exp = annualAtRet;
      for (var y = 1; y <= toRet; y++) { for (var m = 0; m < 12; m++) bal = (bal + sip) * (1 + i); rows.push({ age: v.age + y, bal: bal, flow: sip * 12, phase: "save" }); }
      for (var z = 1; z <= inRet; z++) { bal = (bal - exp) * (1 + r2); rows.push({ age: v.retire + z, bal: Math.max(0, bal), flow: -exp, phase: "spend" }); exp *= 1 + g; }
      var mult = corpus / annualAtRet;
      return {
        big: corpus, bigLabel: "Corpus needed at age " + v.retire,
        stats: [
          { k: "Monthly SIP needed", v: F.inr(sip), dot: "ink" },
          { k: "Expenses at retirement", v: F.inr(annualAtRet / 12) + "/mo", dot: "mari" },
          { k: "Your savings grow to", v: F.inr(fvSav), dot: "leaf" }
        ],
        donut: [{ v: Math.min(fvSav, corpus), cls: "leaf" }, { v: need, cls: "ink" }],
        insight: "Prices rising " + v.infl + "% a year turn today's <b>" + F.inr(v.expense) + "</b> a month into <b>" + F.inr(annualAtRet / 12) + "</b> by age " + v.retire + ". To pay that until age " + v.life + ", you need about <b>" + mult.toFixed(0) + "×</b> your first year's expenses. " +
          (need > 0 ? "Investing <b>" + F.inr(sip) + "</b> a month from now gets you there." : "<b>Your current savings already cover it</b> if they earn " + v.pre + "% a year.") +
          (v.retire < 50 ? " Retiring early means a longer retirement to fund, so many FIRE planners in India aim for 30–35× annual expenses." : ""),
        shareText: "I need " + F.inr(corpus) + " to retire at " + v.retire,
        chart: {
          kind: "area", aria: "Savings by age, building up and then spending down", labels: rows.map(function (x) { return String(x.age); }),
          series: [{ name: "Retirement savings", cls: "mari", values: rows.map(function (x) { return x.bal; }) }],
          tip: function (j) { var x = rows[j]; return tipRows("Age " + x.age, [["mari", "Savings", x.bal]]) + "<br><span>" + (x.phase === "save" ? "Investing " + F.inr(x.flow / 12) + "/mo" : "Spending " + F.inr(-x.flow / 12) + "/mo") + "</span>"; }
        },
        table: { head: ["Age", "Phase", "Yearly investment or spending", "Savings at year end"], rows: rows.map(function (x) { return { cells: [x.age, x.phase === "save" ? "Building" : "Retired", (x.flow < 0 ? "− " : "") + F.inr(Math.abs(x.flow)), F.inr(x.bal)] }; }) }
      };
    }
  };

  /* ---------- Home loan by salary (guides/home-loan-eligibility-salary) ---------- */
  C.eligible = {
    compute: function (v) {
      var i = v.rate / 1200, n = Math.round(v.years * 12), limit = v.salary * v.share / 100;
      var emi = Math.max(0, limit - v.existing), loan = emi * (1 - Math.pow(1 + i, -n)) / i;
      var used = Math.min(v.existing, v.salary), left = Math.max(0, v.salary - used - emi);
      return {
        big: loan, bigLabel: "Home loan you may get",
        stats: [
          { k: "EMI for this loan", v: F.inr(emi), dot: "mari" },
          { k: "Existing EMIs", v: F.inr(v.existing), dot: "ink" },
          { k: "Left each month", v: F.inr(left), dot: "leaf" }
        ],
        donut: [{ v: emi, cls: "mari" }, { v: used, cls: "ink" }, { v: left, cls: "leaf" }],
        insight: emi > 0
          ? "At " + v.share + "% of <b>" + F.inr(v.salary) + "</b>, all your EMIs together can be up to <b>" + F.inr(limit) + "</b>. " +
            (v.existing > 0 ? "After your existing EMIs, <b>" + F.inr(emi) + "</b> is left for the home loan. " : "") +
            "Over " + v.years + " years at " + v.rate + "%, that supports a loan of about <b>" + F.short(loan) + "</b>." +
            (v.salary < 25000 && v.share > 40 ? " Some banks allow only 40% when take-home pay is below ₹25,000, so check that figure too." : "")
          : "Your existing EMIs already use up the <b>" + F.inr(limit) + "</b> a bank would allow at " + v.share + "% of your pay. Closing a loan first, or adding a co-applicant, makes room for a home loan.",
        shareText: "Home loan on a " + F.inr(v.salary) + " salary: about " + F.short(loan)
      };
    }
  };

  /* ---------- Home page mini SIP ---------- */
  C.mini = { compute: function (v) { var r = sipResult(v, simulateSIP(v.amount, v.rate, v.years, 0), "SIP"); r.chart = null; r.table = null; return r; } };
})();
