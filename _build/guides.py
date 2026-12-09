# -*- coding: utf-8 -*-
"""Guides (articles). Each guide: slug, published (YYYY-MM-DD, fixed), title (H1), seo_title, desc, minutes, calc (slug, label), body HTML.
Put <!--ad--> once in the body to place the mid-article ad slot. Numbers in examples were computed with
the same formulas the calculators use; re-check them if you change an example."""

GUIDES = []

GUIDES.append(dict(
    slug="sip-vs-fd",
    published="2026-12-07",  # first went live; never change this
    title="SIP vs FD: which one suits your money?",
    seo_title="SIP vs FD: Returns, Risk and Tax Compared (2026) | Rupify",
    desc="SIP or fixed deposit? A side-by-side look at returns, risk, tax and liquidity with a 10-year example, so you can decide which fits each goal.",
    minutes=7,
    calc=("sip-calculator", "Open the SIP calculator"),
    body="""
<p>Most Indian savers start with a fixed deposit because it is simple and safe. A SIP (Systematic Investment Plan) in a mutual fund can grow money faster but comes with ups and downs. Neither is better for everything. The right choice depends on <b>when you need the money</b> and <b>how much a temporary fall would worry you</b>.</p>

<h2>The quick answer</h2>
<ul>
  <li><b>Money needed within 3 years</b> (emergency fund, a planned purchase, a fee due next year): use an FD, a recurring deposit or a liquid fund.</li>
  <li><b>Money needed in 7 years or more</b> (retirement, a child's higher education, a house down payment far away): an equity SIP has historically done much better than FDs over long periods.</li>
  <li><b>In between, 3 to 7 years:</b> split it, or use hybrid funds that hold both shares and bonds.</li>
</ul>

<h2>A 10-year example</h2>
<p>Say you set aside ₹10,000 every month for 10 years, so ₹12 lakh in total.</p>
<div class="table-wrap"><table class="data"><thead><tr><th>Option</th><th>Assumed return</th><th>Value after 10 years</th></tr></thead><tbody>
<tr><td>Recurring deposit</td><td>6.7% a year</td><td>₹17.09 lakh</td></tr>
<tr><td>Recurring deposit, after 30% tax on interest</td><td>about 4.7% a year</td><td>₹15.32 lakh</td></tr>
<tr><td>Equity SIP</td><td>12% a year</td><td>₹23.23 lakh</td></tr>
<tr><td>Equity SIP, after long-term capital gains tax</td><td>12% a year</td><td>about ₹21.99 lakh</td></tr>
<tr><td>Equity SIP in a weak decade</td><td>8% a year</td><td>₹18.42 lakh</td></tr>
</tbody></table></div>
<p>Even in a weak decade, the SIP in this example ends a little ahead of the deposit, and further ahead after tax. In a good decade it is well ahead. The catch is that the SIP's path is bumpy: in a bad year your balance can fall 20% or more, and you need the patience to keep investing through it.</p>
<!--ad-->
<h2>How they compare</h2>
<div class="table-wrap"><table class="data"><thead><tr><th></th><th>Fixed deposit</th><th>Equity SIP</th></tr></thead><tbody>
<tr><td>Returns</td><td>Fixed when you book it</td><td>Not fixed; depend on the market</td></tr>
<tr><td>Risk of loss</td><td>Very low; bank deposits insured up to ₹5 lakh per bank</td><td>Can fall sharply in the short term</td></tr>
<tr><td>Tax</td><td>Interest taxed every year at your slab rate</td><td>Taxed only when you sell; long-term gains above ₹1.25 lakh a year taxed at 12.5%</td></tr>
<tr><td>Withdrawal</td><td>Early exit usually costs 0.5–1% interest</td><td>Sell any working day; small exit load in some funds within a year</td></tr>
<tr><td>Minimum</td><td>Usually ₹1,000</td><td>Usually ₹500 a month</td></tr>
</tbody></table></div>

<h2>Tax makes a bigger difference than people expect</h2>
<p>FD interest is added to your income and taxed at your slab rate every year, even if you don't withdraw it. In the 30% slab, a 6.7% FD really earns about 4.7% after tax, which is close to inflation. Equity mutual fund gains are taxed only when you sell, and long-term gains up to ₹1.25 lakh a year are tax-free. For people in the 20% or 30% slab, this gap alone often tips long-term money toward SIPs.</p>

<h2>Common mistakes</h2>
<ul>
  <li><b>Stopping a SIP when markets fall.</b> Falls are when your instalments buy the most units. Stopping then locks in the worst part of the ride.</li>
  <li><b>Keeping the emergency fund in equity.</b> Your job loss and a market crash can happen in the same year. Keep 3 to 6 months of expenses in an FD or liquid fund.</li>
  <li><b>Comparing last year's fund return with today's FD rate.</b> Use long-term averages and a cautious number, like 10–12% for diversified equity, when you plan.</li>
</ul>

<h2>A simple way to use both</h2>
<p>Build an emergency fund in FDs first. Then start a SIP for goals more than 7 years away and raise it each year with your salary; a <a href="../../step-up-sip-calculator/">step-up SIP</a> makes a large difference over time. As a goal comes within 2 to 3 years, move that money gradually into FDs so a late market fall can't derail it.</p>
<p class="muted" style="font-size:.9rem">Examples assume constant returns and are for illustration. Mutual fund investments are subject to market risks; past returns don't guarantee future returns.</p>
"""))

GUIDES.append(dict(
    slug="repo-rate-hike-home-loan-emi",
    published="2026-12-07",  # first went live; never change this
    title="RBI raised the repo rate to 6%: what it does to your home loan",
    seo_title="Repo Rate Hike to 6% (Dec 2026): Impact on Home Loan EMI | Rupify",
    desc="RBI raised the repo rate to 6% on 4 December 2026. See how much your home loan EMI or tenure could rise, and what you can do about it.",
    minutes=6,
    calc=("home-loan-emi-calculator", "Recalculate your EMI"),
    body="""
<p>On 4 December 2026 the Reserve Bank of India raised the repo rate by 0.50% to <b>6.00%</b>. It followed a 0.25% rise in October, so rates are up 0.75% in two months. If you have a floating-rate home loan, this will reach you soon.</p>

<h2>Why the repo rate changes your EMI</h2>
<p>Most floating-rate home loans taken since October 2019 are linked to an external benchmark, usually the repo rate. Your bank's rate is the repo rate plus a fixed spread. When RBI raises the repo rate, the bank raises its External Benchmark Lending Rate (EBLR) by the same amount, and your loan rate goes up at the next reset. RBI requires these loans to be reset at least once every three months, and many banks pass on a change within weeks.</p>

<h2>How much more you might pay</h2>
<p>Take a ₹50 lakh loan for 20 years. If it started at 7.25% and the full 0.75% rise is passed on, the rate becomes 8.00%.</p>
<div class="table-wrap"><table class="data"><thead><tr><th>Loan rate</th><th>Monthly EMI</th><th>Total interest over 20 years</th></tr></thead><tbody>
<tr><td>7.25% (before)</td><td>₹39,519</td><td>₹44.85 lakh</td></tr>
<tr><td>7.50%</td><td>₹40,280</td><td>₹46.67 lakh</td></tr>
<tr><td>8.00% (after both hikes)</td><td>₹41,822</td><td>₹50.37 lakh</td></tr>
</tbody></table></div>
<p>That's about ₹2,300 more every month, and over ₹5 lakh more in interest across the loan.</p>
<!--ad-->
<h2>The hidden option: a longer loan</h2>
<p>Many banks don't raise your EMI. They keep it the same and quietly extend the tenure. It feels painless, but it is the costliest choice. In the example above, keeping the EMI at ₹39,519 when the rate rises to 8% stretches a 20-year loan to about <b>23 years and 4 months</b>, and total interest grows to roughly ₹60.7 lakh, about ₹16 lakh more than before the hikes.</p>
<p>Check your bank's message or loan statement after the reset to see which one they chose. If they extended the tenure and you can afford a higher EMI, ask in writing for the EMI to be raised instead.</p>

<h2>What you can do</h2>
<ul>
  <li><b>Raise your EMI rather than the tenure</b>, if your budget allows.</li>
  <li><b>Prepay a little.</b> Floating-rate home loans to individuals have no prepayment charges. Even one extra EMI a year can cut years off the loan. Try the <a href="../../loan-prepayment-calculator/">prepayment calculator</a>.</li>
  <li><b>Check your spread.</b> If your loan is old and your spread is high compared with what the bank offers new customers, ask for a conversion to the current rate. Banks often allow it for a small fee.</li>
  <li><b>Consider a balance transfer</b> if another lender's rate is clearly lower. Include processing and legal fees in the comparison.</li>
</ul>

<h2>What about fixed deposits?</h2>
<p>Rate rises usually push deposit rates up too, but more slowly and not always by the same amount. If you are about to book a long FD, it can be worth waiting a few weeks to see how banks respond. The <a href="../../interest-rates/">latest rates page</a> shows the current numbers with their dates.</p>
<p class="muted" style="font-size:.9rem">Figures are illustrations for a new ₹50 lakh, 20-year loan. Your bank's actual reset date, spread and new rate decide your real EMI.</p>
"""))

GUIDES.append(dict(
    slug="new-vs-old-tax-regime",
    published="2026-12-07",  # first went live; never change this
    title="New vs old tax regime for FY 2026-27: who should pick which",
    seo_title="New vs Old Tax Regime FY 2026-27: Break-even Deductions | Rupify",
    desc="See how much in deductions you need for the old tax regime to beat the new one at salaries from ₹10 lakh to ₹40 lakh, with worked examples.",
    minutes=7,
    calc=("income-tax-calculator", "Compare both regimes for your salary"),
    body="""
<p>The Union Budget 2026 left the tax slabs unchanged, so FY 2026-27 (1 April 2026 to 31 March 2027) uses the same rules as last year. The new regime has lower rates and a ₹12 lakh rebate but almost no deductions. The old regime has higher rates but lets you subtract 80C, 80D, HRA, home loan interest and more. Which one wins depends on how much you can deduct.</p>

<h2>The short answer</h2>
<p>For most salaried people the <b>new regime is cheaper</b>. The old regime wins only if your deductions are large, typically when you pay high rent (HRA) <i>and</i> have a home loan.</p>

<h2>How much you need to deduct for the old regime to win</h2>
<p>The table shows, for each salary, how much you must deduct under the old regime (on top of its ₹50,000 standard deduction) just to pay the same tax as the new regime. Deduct more than this and the old regime is cheaper.</p>
<div class="table-wrap"><table class="data"><thead><tr><th>Gross salary</th><th>Tax, new regime</th><th>Old regime breaks even at deductions of</th></tr></thead><tbody>
<tr><td>₹10 lakh</td><td>₹0</td><td>₹4.5 lakh</td></tr>
<tr><td>₹12.75 lakh</td><td>₹0</td><td>₹7.25 lakh</td></tr>
<tr><td>₹15 lakh</td><td>₹97,500</td><td>about ₹5.45 lakh</td></tr>
<tr><td>₹20 lakh</td><td>₹1,92,400</td><td>about ₹7.1 lakh</td></tr>
<tr><td>₹25 lakh and above</td><td>₹3,19,800 at ₹25 lakh</td><td>about ₹8 lakh</td></tr>
</tbody></table></div>
<p>For comparison, the common deductions add up like this: 80C up to ₹1.5 lakh, your own NPS ₹50,000, health insurance ₹25,000 to ₹75,000, and home loan interest up to ₹2 lakh. That's about ₹4.5 lakh before HRA. So without a big HRA exemption, it is hard to reach the break-even point at most salaries.</p>
<!--ad-->
<h2>Worked example</h2>
<p>Priya earns ₹15 lakh. She invests ₹1.5 lakh under 80C and pays ₹25,000 for health insurance, and has no home loan or HRA.</p>
<ul>
  <li><b>New regime:</b> taxable income ₹14.25 lakh after the ₹75,000 standard deduction. Tax ₹93,750 plus 4% cess = <b>₹97,500</b>.</li>
  <li><b>Old regime:</b> taxable income ₹12.75 lakh. Tax ₹1,95,000 plus cess = <b>₹2,02,800</b>.</li>
</ul>
<p>The new regime saves her about ₹1.05 lakh. Even if she added NPS and a ₹2 lakh home loan interest deduction, she would still be just short of break-even.</p>

<h2>The ₹12 lakh rebate, explained</h2>
<p>Under the new regime, if your taxable income is ₹12 lakh or less, a rebate of up to ₹60,000 wipes out the tax. With the ₹75,000 standard deduction, a salary up to ₹12.75 lakh pays nothing. Just above the limit, marginal relief makes sure your tax is never more than the income above ₹12 lakh, so a small raise never leaves you worse off.</p>

<h2>Things to remember</h2>
<ul>
  <li>Salaried people can switch regimes every year when they file the return, whatever they told their employer.</li>
  <li>Employer NPS contributions are deductible in both regimes, so they don't change the comparison.</li>
  <li>The rebate doesn't apply to income taxed at special rates, such as some capital gains.</li>
  <li>Don't buy insurance or lock money into investments only for 80C. If the new regime suits you, those deductions save nothing.</li>
</ul>
<p class="muted" style="font-size:.9rem">For resident individuals below 60 with salary income. The new Income-tax Act, 2025 renumbered sections from April 2026; familiar names like 80C are used here. Check complex cases with a chartered accountant.</p>
"""))

GUIDES.append(dict(
    slug="prepay-home-loan-or-invest",
    published="2026-12-07",  # first went live; never change this
    title="Prepay your home loan or invest the money?",
    seo_title="Prepay Home Loan or Invest in SIP? A Worked Comparison | Rupify",
    desc="Should spare money go into home loan prepayment or a SIP? A 20-year comparison at different returns shows when each one wins.",
    minutes=6,
    calc=("loan-prepayment-calculator", "Try the prepayment calculator"),
    body="""
<p>If you have a home loan and some money left over each month, you face a classic question: pay the loan off faster, or invest the extra? Both are good choices. The right one depends on your loan rate, the return you can realistically expect, and how much certainty you want.</p>

<h2>The basic rule</h2>
<p>Prepaying gives a <b>guaranteed, tax-free return equal to your loan rate</b>. Investing wins only if it earns more than that after tax, and it comes with risk. If your loan is at 8%, prepaying is like a safe 8% investment, which is better than any FD today.</p>

<h2>A 20-year comparison</h2>
<p>Take a ₹50 lakh home loan at 8% for 20 years, with an EMI of ₹41,822. You have an extra ₹10,000 a month.</p>
<ul>
  <li><b>Plan A, prepay:</b> add ₹10,000 to every EMI. The loan closes after about 13 years instead of 20, saving roughly ₹20 lakh in interest. From then on, you invest the full ₹51,822 a month until year 20.</li>
  <li><b>Plan B, invest:</b> pay the normal EMI for 20 years and put ₹10,000 a month into a SIP for the whole period.</li>
</ul>
<div class="table-wrap"><table class="data"><thead><tr><th>Investment return</th><th>Plan A wealth at year 20</th><th>Plan B wealth at year 20</th></tr></thead><tbody>
<tr><td>8% a year</td><td>₹58.5 lakh</td><td>₹59.3 lakh</td></tr>
<tr><td>10% a year</td><td>₹63.2 lakh</td><td>₹76.6 lakh</td></tr>
<tr><td>12% a year</td><td>₹68.4 lakh</td><td>₹99.9 lakh</td></tr>
</tbody></table></div>
<p>When investments earn about the same as the loan rate, both plans end almost level. When equity does well over 20 years, investing comes out well ahead before tax. But Plan A's result is certain for the first 13 years, while Plan B depends entirely on the market.</p>
<!--ad-->
<h2>When to lean toward prepaying</h2>
<ul>
  <li>Your loan rate is high, around 9% or more.</li>
  <li>You are in the new tax regime, so home loan interest gives you no tax benefit.</li>
  <li>Debt makes you anxious, or your income is uncertain.</li>
  <li>You are within 10 years of retirement and want to be debt-free.</li>
</ul>

<h2>When to lean toward investing</h2>
<ul>
  <li>Your loan rate is low and you claim the ₹2 lakh interest deduction under the old regime.</li>
  <li>You have 15 years or more and can sit through market falls without stopping your SIP.</li>
  <li>You haven't yet built an emergency fund or retirement savings. Those come first.</li>
</ul>

<h2>A balanced approach</h2>
<p>Many people split the extra money, or invest it and use annual bonuses for lump-sum prepayments. If you prepay, ask the bank to <b>reduce the tenure, not the EMI</b>; it saves much more interest. Floating-rate home loans to individuals carry no prepayment charges under RBI rules.</p>
<p class="muted" style="font-size:.9rem">The comparison assumes constant rates and returns and ignores tax on investment gains. Real results will differ.</p>
"""))

GUIDES.append(dict(
    slug="ppf-guide",
    published="2026-12-07",  # first went live; never change this
    title="PPF explained: a simple guide for first-time investors",
    seo_title="PPF Explained: Interest, Rules, Withdrawals and Tax (2026) | Rupify",
    desc="How the Public Provident Fund works: 7.1% interest, ₹1.5 lakh limit, 15-year lock-in, withdrawals, loans, extensions and why it's tax-free.",
    minutes=6,
    calc=("ppf-calculator", "Open the PPF calculator"),
    body="""
<p>The Public Provident Fund (PPF) is a government-backed savings account for the long term. It pays a fixed rate set every quarter, currently <b>7.1% a year</b> for October to December 2026, and the money you earn is completely tax-free. It suits anyone who wants safe, steady growth for goals 15 years or more away.</p>

<h2>The key rules</h2>
<ul>
  <li><b>Deposit:</b> at least ₹500 and at most ₹1.5 lakh in each financial year, in one go or in parts.</li>
  <li><b>Lock-in:</b> 15 full financial years from the year you open it.</li>
  <li><b>Where:</b> any post office or most banks, often online if you already bank there.</li>
  <li><b>One account per person.</b> You can also open one for a minor child, but the ₹1.5 lakh limit covers both accounts together.</li>
</ul>

<h2>How much can it grow?</h2>
<div class="table-wrap"><table class="data"><thead><tr><th>You invest each year</th><th>For</th><th>Maturity value at 7.1%</th></tr></thead><tbody>
<tr><td>₹50,000</td><td>15 years</td><td>₹13.56 lakh</td></tr>
<tr><td>₹1.5 lakh</td><td>15 years</td><td>₹40.68 lakh</td></tr>
<tr><td>₹1.5 lakh</td><td>20 years</td><td>₹66.58 lakh</td></tr>
<tr><td>₹1.5 lakh</td><td>25 years</td><td>₹1.03 crore</td></tr>
</tbody></table></div>
<p>Notice how the last 10 years add more than the first 15. That's compounding, and it's why extending a PPF account is often worthwhile.</p>
<!--ad-->
<h2>Why deposit before the 5th of April</h2>
<p>PPF interest for each month is calculated on the lowest balance between the 5th and the last day of that month. Money deposited on or before the 5th earns interest for that month; money deposited on the 6th waits until the next month. Depositing your full year's amount before 5 April earns interest for all 12 months.</p>

<h2>Tax: exempt, exempt, exempt</h2>
<p>Under the old regime, deposits count toward the ₹1.5 lakh Section 80C deduction. Under either regime, the yearly interest and the maturity amount are tax-free. Few safe investments offer that.</p>

<h2>Getting money out before 15 years</h2>
<ul>
  <li><b>Loan:</b> from the 3rd to the 6th financial year, you can borrow against your balance at a low rate.</li>
  <li><b>Partial withdrawal:</b> from the 7th financial year, once a year, up to a limit based on your balance.</li>
  <li><b>Premature closure:</b> after 5 years, only for specific reasons such as serious illness or higher education, with a small cut in interest.</li>
</ul>

<h2>After 15 years</h2>
<p>You can close the account and take everything tax-free, or extend it in blocks of 5 years, with or without fresh deposits. If you don't need the money, extending keeps tax-free compounding going.</p>

<h2>Is PPF right for you?</h2>
<p>PPF is excellent as the safe part of long-term savings, especially for people in higher tax slabs. Its 7.1% may trail equity over 15 years, so many people combine it with a SIP: PPF for certainty, the SIP for growth.</p>
<p class="muted" style="font-size:.9rem">The government can change the PPF rate every quarter; the whole balance earns whatever rate applies at the time. Check the <a href="../../interest-rates/">latest rates</a>.</p>
"""))

GUIDES.append(dict(
    slug="home-loan-eligibility-salary",
    published="2026-12-07",  # first went live; never change this
    title="How much home loan can you get on your salary?",
    seo_title="Home Loan Eligibility by Salary: How Much Can You Borrow? | Rupify",
    desc="Banks size your home loan from your take-home pay, existing EMIs, tenure and the property value. See typical loan amounts for salaries from ₹40,000 to ₹1.5 lakh.",
    minutes=6,
    calc=("home-loan-emi-calculator", "Check the EMI for your loan"),
    body="""
<p>Before you start house hunting, it helps to know roughly how much a bank will lend you. Banks don't look at your salary alone. They look at how much EMI you can carry, how long you can repay, and how much the property is worth.</p>

<h2>The 50% rule</h2>
<p>Most banks want all your EMIs together, including the new home loan, to stay within about <b>40% to 50% of your take-home pay</b>. Lenders call this the FOIR (fixed obligation to income ratio). Higher incomes and strong credit scores may be allowed a little more.</p>

<h2>Typical loan amounts</h2>
<p>Assuming an 8% interest rate, a 20-year tenure and no other loans:</p>
<div class="table-wrap"><table class="data"><thead><tr><th>Monthly take-home pay</th><th>Loan at 40% of pay as EMI</th><th>Loan at 50% of pay as EMI</th></tr></thead><tbody>
<tr><td>₹40,000</td><td>₹19.1 lakh</td><td>₹23.9 lakh</td></tr>
<tr><td>₹60,000</td><td>₹28.7 lakh</td><td>₹35.9 lakh</td></tr>
<tr><td>₹80,000</td><td>₹38.3 lakh</td><td>₹47.8 lakh</td></tr>
<tr><td>₹1,00,000</td><td>₹47.8 lakh</td><td>₹59.8 lakh</td></tr>
<tr><td>₹1,50,000</td><td>₹71.7 lakh</td><td>₹89.7 lakh</td></tr>
</tbody></table></div>
<!--ad-->
<h2>What changes the amount</h2>
<ul>
  <li><b>Existing EMIs.</b> A ₹10,000 car EMI on a ₹1 lakh salary drops the eligible loan from about ₹59.8 lakh to about ₹47.8 lakh at the 50% limit.</li>
  <li><b>Tenure.</b> With a ₹50,000 EMI at 8%, you can borrow about ₹52 lakh over 15 years, ₹60 lakh over 20, ₹65 lakh over 25 and ₹68 lakh over 30. Longer tenure raises eligibility but costs much more interest.</li>
  <li><b>Your age.</b> Banks usually want the loan repaid by about 60 for salaried people, which limits tenure as you get older.</li>
  <li><b>Interest rate.</b> A higher rate means a bigger EMI for the same loan, so eligibility falls when rates rise.</li>
  <li><b>Co-applicant.</b> Adding an earning spouse or parent combines incomes and can raise the amount a lot.</li>
  <li><b>Credit score.</b> A score above about 750 gets better rates and higher limits.</li>
</ul>

<h2>The property value cap</h2>
<p>RBI limits how much of the property's value a bank can lend: up to 90% for loans up to ₹30 lakh, 80% for loans from ₹30 lakh to ₹75 lakh, and 75% above ₹75 lakh. The rest is your down payment. Stamp duty and registration charges usually aren't financed, so budget for them separately.</p>

<h2>Borrow what's comfortable, not the maximum</h2>
<p>The bank's limit is the most you can borrow, not what you should. Leave room for rate rises (rates rose 0.75% in late 2026 alone), school fees, and an emergency fund. Many planners suggest keeping the home loan EMI nearer 30% to 35% of take-home pay.</p>
<p class="muted" style="font-size:.9rem">Amounts are estimates. Each bank applies its own rules for income, age, employer and property; confirm with the lender before you commit to a purchase.</p>
"""))
