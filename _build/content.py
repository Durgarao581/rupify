# -*- coding: utf-8 -*-
"""Article text and FAQs for every page. Edit freely; run build.py afterwards.
Use <!--ad--> once inside a calculator article to place the mid-article ad slot.
Text pages (about, contact, privacy-policy, disclaimer, terms) are Python format strings:
write {site_name}, {contact_email} etc. for settings, and never use other curly braces there."""

PAGES_CONTENT = {}
FAQS = {}
# (page, question) -> (address, link text) shown after that answer
FAQ_LINKS = {
    ("home-loan-emi-calculator", "How much home loan can I get on my salary?"):
        ("../guides/home-loan-eligibility-salary/", "Check the loan for your salary"),
}

# ---------------------------------------------------------------------------
PAGES_CONTENT["sip-calculator"] = """
<h2>What is a SIP?</h2>
<p>A Systematic Investment Plan (SIP) lets you put a fixed amount into a mutual fund every month, straight from your bank account. Each instalment buys units at that day's price, so you buy more units when markets are low and fewer when they are high. Over long periods this smooths out the ups and downs, and compounding does the heavy lifting.</p>

<h2>How this SIP calculator works</h2>
<p>Enter how much you will invest each month, the yearly return you expect and for how many years. The calculator assumes each instalment goes in at the start of the month and grows at a steady monthly rate, which is how most fund houses and calculators estimate SIP returns.</p>
<div class="formula">M = P × [ ( (1 + i)<sup>n</sup> − 1 ) ÷ i ] × (1 + i)</div>
<ul>
  <li><b>M</b> is the value at the end</li>
  <li><b>P</b> is your monthly instalment</li>
  <li><b>i</b> is the monthly return, which is the yearly return ÷ 12 ÷ 100</li>
  <li><b>n</b> is the number of monthly instalments</li>
</ul>

<h3>Worked example</h3>
<p>Investing ₹10,000 a month for 15 years at an expected 12% a year: you put in ₹18 lakh in total, and the estimated value comes to about <b>₹50.46 lakh</b>. Around ₹32.46 lakh of that is returns. Stretch the same SIP to 20 years and it crosses ₹99 lakh, which shows why starting early matters more than the amount.</p>
<!--ad-->
<h2>What return should I assume?</h2>
<p>Mutual fund returns are not fixed. Many people plan with 10–12% a year for diversified equity funds over 10 years or more, 7–9% for hybrid funds and 6–7% for debt funds. Use a lower number if you want a cautious plan; the result will only be a pleasant surprise if markets do better.</p>
<div class="note"><strong>Remember inflation.</strong> The calculator also tells you what the final amount is worth in today's money, assuming prices rise 6% a year. A crore in 20 years buys much less than a crore today.</div>

<h2>Tax on SIP returns</h2>
<p>Each SIP instalment is treated as a separate investment. For equity funds, gains on units held over 12 months are long-term capital gains, taxed at 12.5% above ₹1.25 lakh of gains a year; units sold within 12 months are taxed at 20%. Gains on debt funds bought after April 2023 are taxed at your slab rate. Check the current rules before you redeem.</p>
"""
FAQS["sip-calculator"] = [
    ("Is the SIP calculator result guaranteed?", "No. Mutual fund returns depend on markets. The calculator shows what happens if your investment earns the return you enter, every year, which real markets never do exactly. Use it to plan, not as a promise."),
    ("What is the minimum SIP amount?", "Most mutual funds accept SIPs from ₹500 a month, and some from ₹100. The calculator starts at ₹500."),
    ("Can I stop or pause a SIP?", "Yes. You can pause or stop a SIP anytime without penalty, though exit loads may apply if you redeem units within a year in some funds."),
    ("Which is better, SIP or lumpsum?", "A SIP spreads your buying over time and suits a monthly salary. A lumpsum can do better in a rising market but carries the risk of investing everything at a high point. Many people do both."),
    ("Why does the calculator assume investment at the start of the month?", "That matches how SIP returns are usually estimated in India. If you invest at the end of the month instead, the final value is slightly lower, by about one month of returns."),
]

# ---------------------------------------------------------------------------
PAGES_CONTENT["step-up-sip-calculator"] = """
<h2>What is a step-up SIP?</h2>
<p>A step-up SIP, also called a top-up SIP, increases your monthly instalment by a fixed percentage every year. It matches the way salaries grow: you start with what you can afford today and raise it after each hike, without having to start a new SIP.</p>

<h2>How the calculation works</h2>
<p>The calculator runs month by month. For the first 12 months it invests your starting amount. At the start of each new year the instalment rises by the percentage you choose, and every instalment grows at the monthly rate of your expected return until the end.</p>

<h3>Worked example</h3>
<p>Start at ₹10,000 a month, raise it by 10% every year, and assume 12% returns for 20 years. You invest about ₹68.7 lakh in total and the estimated value is close to <b>₹1.99 crore</b>. A flat ₹10,000 SIP for the same 20 years reaches about ₹99.9 lakh. The yearly step-up nearly doubles the outcome, and by year 20 your SIP is about ₹61,000 a month.</p>
<!--ad-->
<h2>How much should I step up?</h2>
<p>A step-up of 5–10% a year is common because it stays below typical salary growth. If your income rises faster, a bigger step-up reaches your goal sooner. Even 5% makes a large difference over 15 to 20 years.</p>
<div class="note"><strong>Tip:</strong> Most fund platforms let you set the yearly top-up once when you start the SIP, so it happens automatically.</div>
"""
FAQS["step-up-sip-calculator"] = [
    ("Is step-up the same as top-up SIP?", "Yes. Fund houses use both names for a SIP whose amount rises automatically each year, either by a percentage or a fixed rupee amount."),
    ("Can I change the step-up later?", "Usually you can cancel the SIP and register a new one with a different top-up. The units you already hold are not affected."),
    ("Does a step-up SIP change the tax?", "No. Each instalment is still treated as a separate purchase for capital gains tax, the same as a regular SIP."),
    ("What if my salary does not rise one year?", "You can pause or reduce the SIP. The calculator assumes the step-up happens every year, so treat the result as the plan, not a commitment."),
]

# ---------------------------------------------------------------------------
PAGES_CONTENT["lumpsum-calculator"] = """
<h2>What is a lumpsum investment?</h2>
<p>A lumpsum is money you invest in one go, such as a bonus, the proceeds of a property sale or a maturing FD. The whole amount starts compounding from day one.</p>
<h2>Formula</h2>
<div class="formula">A = P × (1 + r)<sup>t</sup></div>
<p><b>P</b> is the amount invested, <b>r</b> the yearly return as a decimal and <b>t</b> the number of years. The calculator compounds once a year.</p>
<h3>Worked example</h3>
<p>₹5 lakh invested for 10 years at 12% a year grows to about <b>₹15.53 lakh</b>, a little over three times the original amount. At 12% money doubles roughly every 6 years.</p>
<!--ad-->
<h2>The rule of 72</h2>
<p>Divide 72 by the yearly return to estimate how many years your money takes to double. At 8% that's about 9 years; at 12% about 6. The calculator shows the exact figure for your rate.</p>
<h2>Lumpsum or SIP?</h2>
<p>If the money is already in hand and your horizon is long, investing it at once gives it the most time to grow. If you are worried about market timing, a Systematic Transfer Plan (STP) moves it from a liquid fund into equity over a few months, which combines both approaches.</p>
"""
FAQS["lumpsum-calculator"] = [
    ("Is a lumpsum riskier than a SIP?", "It carries timing risk: if markets fall soon after you invest, the whole amount is affected. Over long periods the difference usually narrows."),
    ("What is the minimum lumpsum investment in mutual funds?", "Many funds accept ₹1,000 or ₹5,000 as a first investment. The calculator starts at ₹5,000."),
    ("Does the calculator include fund expenses?", "No. Enter a return that is already net of costs, or lower your expected return slightly to allow for the expense ratio."),
]

# ---------------------------------------------------------------------------
_EMI_FORMULA = """
<h2>How EMI is calculated</h2>
<div class="formula">EMI = P × r × (1 + r)<sup>n</sup> ÷ [ (1 + r)<sup>n</sup> − 1 ]</div>
<ul>
  <li><b>P</b> is the loan amount</li>
  <li><b>r</b> is the monthly interest rate, which is the yearly rate ÷ 12 ÷ 100</li>
  <li><b>n</b> is the number of monthly instalments</li>
</ul>
<p>Every EMI has two parts: interest on the balance still owed, and the rest, which reduces the balance. In the early years most of the EMI goes to interest. Open the repayment schedule above to see the split change month by month.</p>
"""

PAGES_CONTENT["home-loan-emi-calculator"] = _EMI_FORMULA + """
<h3>Worked example</h3>
<p>A ₹50 lakh home loan at 8% for 20 years has an EMI of about <b>₹41,822</b>. Over the full term you repay about ₹1 crore, so the interest is roughly ₹50.4 lakh, about as much as you borrowed. Paying just one extra EMI each year would close the loan around three years early and save over ₹9 lakh in interest.</p>
<!--ad-->
<h2>Repo rate and your home loan</h2>
<p>Most floating-rate home loans in India are linked to the RBI repo rate through the bank's External Benchmark Lending Rate (EBLR). When RBI raises the repo rate, the bank's benchmark rises too, and your EMI or tenure goes up at the next reset. The RBI raised the repo rate to 6% on 4 December 2026. See the <a href="../interest-rates/">latest rates</a>.</p>
<p>When rates rise, banks often extend the tenure instead of raising the EMI. That keeps your monthly outgo the same but can add years of interest. Ask your bank to raise the EMI instead if you can afford it.</p>

<h2>Ways to lower the total cost</h2>
<ul>
  <li><b>Bigger down payment.</b> Every lakh you don't borrow saves its interest for the full tenure.</li>
  <li><b>Shorter tenure.</b> A 15-year loan has a higher EMI than a 20-year one but much lower total interest.</li>
  <li><b>Prepay when you can.</b> Floating-rate home loans to individuals have no prepayment charges. Try the <a href="../loan-prepayment-calculator/">prepayment calculator</a>.</li>
  <li><b>Check your rate every year.</b> If your bank's spread is high, a balance transfer or a request to switch to the current rate can cut it.</li>
</ul>
<h2>Tax benefits on a home loan</h2>
<p>Under the old tax regime, interest of up to ₹2 lakh a year on a self-occupied house and principal repayment within the ₹1.5 lakh Section 80C limit can be deducted. The new regime doesn't allow these for a self-occupied home. Compare both in the <a href="../income-tax-calculator/">income tax calculator</a>.</p>
"""
FAQS["home-loan-emi-calculator"] = [
    ("How much home loan can I get on my salary?", "Banks usually keep all your EMIs within 40 to 50% of your take-home pay. If you take home ₹1 lakh a month and have no other loans, an EMI of about ₹40,000 to ₹50,000 is typical."),
    ("Does the EMI change during the loan?", "On a floating-rate loan, yes. When the bank's benchmark rate changes, either the EMI or the remaining tenure is adjusted. Fixed-rate loans keep the same EMI."),
    ("Are there charges for prepaying a home loan?", "For floating-rate loans to individuals, banks cannot charge prepayment or foreclosure fees under RBI rules. Fixed-rate loans may carry a fee; check your agreement."),
    ("Is processing fee included in this calculator?", "No. The calculator shows EMI and interest only. Add processing fees, insurance and legal charges separately when planning."),
    ("What is the maximum home loan tenure?", "Most banks offer up to 30 years, limited by your retirement age."),
]

PAGES_CONTENT["personal-loan-emi-calculator"] = _EMI_FORMULA + """
<h3>Worked example</h3>
<p>A ₹5 lakh personal loan at 11.5% for 3 years has an EMI of about <b>₹16,488</b>. Total interest comes to about ₹93,600. The same loan at 14% would cost around ₹1.15 lakh in interest, so a couple of percentage points make a real difference.</p>
<!--ad-->
<h2>What decides your personal loan rate</h2>
<p>Personal loans are unsecured, so lenders price them on your risk: your credit score, income, employer and existing loans. Rates at large banks start around 10% for strong profiles and can go above 20% for others. Pre-approved offers from the bank where your salary is credited are often the cheapest.</p>
<h2>Check the full cost, not just the EMI</h2>
<ul>
  <li><b>Processing fee:</b> often 1 to 2.5% of the loan, plus GST, taken out before the money reaches you.</li>
  <li><b>Prepayment charges:</b> fixed-rate personal loans commonly charge 2 to 4% if you close early.</li>
  <li><b>Insurance add-ons:</b> some lenders bundle loan protection insurance. You can usually decline it.</li>
</ul>
<div class="note"><strong>Keep it short.</strong> A longer tenure makes the EMI smaller but you pay interest for longer. Choose the shortest tenure whose EMI you can comfortably pay.</div>
"""
FAQS["personal-loan-emi-calculator"] = [
    ("What is a good personal loan interest rate?", "As of January 2027, large banks' starting rates are around 10% to 10.5% a year for borrowers with strong credit. Anything above 16 to 18% is expensive; compare offers first."),
    ("Can I prepay a personal loan?", "Usually yes, often after paying 6 to 12 EMIs. Many lenders charge a fee of a few percent of the amount prepaid on fixed-rate loans."),
    ("Does a personal loan affect my credit score?", "Applying creates a hard enquiry, and paying EMIs on time builds your score. Missing EMIs lowers it sharply."),
    ("Why is tenure in months here?", "Personal loans are usually offered for 12 to 84 months, so months are easier to compare with lender offers."),
]

PAGES_CONTENT["car-loan-emi-calculator"] = _EMI_FORMULA + """
<h3>Worked example</h3>
<p>A ₹8 lakh car loan at 9% for 5 years has an EMI of about <b>₹16,607</b>, and you pay roughly ₹1.96 lakh in interest. Borrowing ₹6 lakh instead, with a bigger down payment, cuts the EMI to about ₹12,450.</p>
<!--ad-->
<h2>The 20/4/10 rule of thumb</h2>
<p>A simple guide many people use: pay at least 20% as down payment, keep the loan to 4 years or less, and keep the EMI under 10% of your monthly income. It keeps a fast-depreciating asset from straining your budget.</p>
<h2>New and used car loans</h2>
<p>Used car loans usually cost 2 to 5 percentage points more than new car loans and have shorter tenures. Compare the bank's rate with the dealer's finance offer; a lower rate with a high processing fee may cost more overall.</p>
"""
FAQS["car-loan-emi-calculator"] = [
    ("How much down payment should I make on a car?", "Banks finance up to 80 to 100% of the on-road price for some buyers, but paying at least 20% upfront keeps the EMI and interest lower."),
    ("Is a car loan's interest tax deductible?", "For salaried individuals, generally no. Businesses and professionals using the car for work may claim interest and depreciation as expenses; ask a tax adviser."),
    ("Can I foreclose a car loan?", "Yes. Fixed-rate car loans often carry a foreclosure charge of a few percent of the outstanding amount."),
]

# ---------------------------------------------------------------------------
PAGES_CONTENT["loan-prepayment-calculator"] = """
<h2>How prepayment saves money</h2>
<p>Banks charge interest every month on the balance you still owe. When you pay extra, that money goes straight to reducing the balance, so every future month's interest is smaller. The earlier in the loan you prepay, the more interest it saves.</p>
<h3>Worked example</h3>
<p>Say ₹40 lakh is outstanding at 8% with 18 years left. Without prepayment you will pay about ₹35.6 lakh more in interest. Prepay ₹3 lakh after a year and add ₹5,000 to every EMI, and interest drops to about ₹21.3 lakh, a saving of roughly <b>₹14.3 lakh</b>, and the loan ends almost 6 years early.</p>
<!--ad-->
<h2>Reduce tenure or reduce EMI?</h2>
<p>After a prepayment, banks let you either keep the EMI and shorten the loan, or keep the end date and lower the EMI. Reducing tenure saves much more interest. Reducing EMI frees up monthly cash flow, which helps if your budget is tight. Switch between the two above to see the difference for your loan.</p>
<h2>Prepay the loan or invest the money?</h2>
<p>Prepaying a loan gives a guaranteed, tax-free return equal to your loan rate. Investing may earn more but with risk. A common approach is to keep an emergency fund first, then prepay high-rate loans, and invest for long-term goals alongside. If your home loan interest gives you a tax deduction under the old regime, the effective rate is a little lower.</p>
<div class="note"><strong>No penalty on floating-rate loans.</strong> RBI rules don't allow banks to charge prepayment fees on floating-rate loans to individuals. Fixed-rate loans may carry a fee.</div>
"""
FAQS["loan-prepayment-calculator"] = [
    ("How often can I prepay my home loan?", "Most banks allow part-prepayment as often as you like, sometimes with a minimum amount such as one EMI. You can do it at the branch or through net banking."),
    ("Does prepayment reduce EMI automatically?", "No. Most banks reduce the tenure by default. If you want a lower EMI instead, ask the bank in writing."),
    ("Is prepaying better than investing in a SIP?", "It depends on your loan rate, your tax situation and how much risk you can take. Prepaying is a guaranteed saving at your loan rate; a SIP may earn more but isn't guaranteed."),
    ("Does this calculator account for rate changes?", "No. It assumes your current rate stays the same for the rest of the loan."),
]

# ---------------------------------------------------------------------------
PAGES_CONTENT["fd-calculator"] = """
<h2>How FD interest is calculated</h2>
<p>Most banks add interest to a cumulative fixed deposit every quarter, so the interest itself starts earning interest. The formula is:</p>
<div class="formula">A = P × (1 + r ÷ n)<sup>n × t</sup></div>
<p><b>P</b> is your deposit, <b>r</b> the yearly rate as a decimal, <b>n</b> how many times a year interest is added (4 for quarterly) and <b>t</b> the tenure in years. If you choose to receive interest as a payout, it isn't compounded: choose "Monthly interest" at the top for a monthly payout, or pick "Paid out (simple)" for a quarterly one.</p>
<h3>Worked example</h3>
<p>₹1 lakh for 3 years at 6.60% with quarterly compounding matures at about <b>₹1,21,699</b>. The effective yearly yield is about 6.77%, a little higher than the card rate because of compounding.</p>
<h2>Monthly interest on ₹1 lakh, ₹5 lakh and ₹10 lakh</h2>
<p>What an FD pays you every month if you take the interest out instead of leaving it in. Your deposit comes back in full at the end.</p>
<!--fd-monthly-table-->
<p>Banks such as SBI, HDFC Bank, ICICI Bank and Canara Bank work out the interest for the quarter and pay it every month at a discounted value, because you get part of it early. So the monthly amount is a little less than the yearly interest divided by 12. The table and the calculator use this method:</p>
<div class="formula">Monthly interest = P × r ÷ (1,200 + r)</div>
<p>Here <b>r</b> is the yearly rate in percent. For ₹1 lakh at 7%, that is 1,00,000 × 7 ÷ 1,207 = <b>₹580</b> a month, against ₹583 without the discount. Your bank may differ by a few rupees because of rounding and the days in a part month, and it may offer monthly payout only on longer FDs.</p>
<!--ad-->
<h2>Tax on FD interest</h2>
<p>FD interest is added to your income and taxed at your slab rate. Banks deduct TDS once interest crosses the yearly threshold, which is higher for senior citizens. If your total income is below the taxable limit, you can submit Form 15G (or 15H if you are 60 or older) to avoid TDS. A 5-year tax-saver FD qualifies for the Section 80C deduction under the old regime.</p>
<h2>Is my FD safe?</h2>
<p>Deposits in banks are insured by the Deposit Insurance and Credit Guarantee Corporation (DICGC) up to ₹5 lakh per depositor per bank, covering principal and interest together. Small finance banks often pay higher rates and are covered by the same insurance.</p>
<p>See the <a href="../interest-rates/">latest FD rates</a> at large banks.</p>
"""
FAQS["fd-calculator"] = [
    ("Do senior citizens get higher FD rates?", "Yes. Most banks add 0.25% to 0.75% for depositors aged 60 and above. Enter the senior citizen rate in the calculator to see your maturity."),
    ("What happens if I break an FD early?", "Banks usually pay the rate for the period the deposit actually stayed, minus a penalty of about 0.5 to 1%. Tax-saver FDs cannot be broken before 5 years."),
    ("Is FD interest paid monthly or at maturity?", "You choose when you open it. In a cumulative FD the interest is reinvested and paid at maturity; in a non-cumulative FD it is paid out monthly, quarterly or yearly."),
    ("Why does my bank's calculator show a slightly different number?", "Banks calculate interest on actual days and may round each quarter. Small differences of a few rupees are normal."),
]

# ---------------------------------------------------------------------------
PAGES_CONTENT["rd-calculator"] = """
<h2>How RD interest is calculated</h2>
<p>In a recurring deposit you deposit the same amount every month. Banks and India Post compound RD interest every quarter. Each instalment earns interest only for the months it stays invested, so the first one grows the most and the last one hardly at all. The calculator adds up the value of every instalment:</p>
<div class="formula">M = Σ R × (1 + r ÷ 400)<sup>k ÷ 3</sup>, for k = 1 to n months remaining</div>
<h3>Worked example</h3>
<p>Depositing ₹5,000 a month for 5 years at 6.70% (the post office RD rate for January to March 2027) gives a maturity of about <b>₹3,56,829</b>. You deposit ₹3 lakh and earn about ₹56,800 in interest.</p>
<!--ad-->
<h2>RD or SIP?</h2>
<p>An RD gives a fixed, guaranteed return and suits short goals of 1 to 3 years. A SIP in a mutual fund can earn more over 5 years or longer but its value moves with the market. Interest on an RD is taxed at your slab rate every year.</p>
<h2>Missed instalments</h2>
<p>Banks and the post office charge a small penalty if you miss a monthly deposit, and several missed instalments can close the account. Set up an auto-debit from your savings account.</p>
"""
FAQS["rd-calculator"] = [
    ("What is the current post office RD rate?", "6.70% a year, compounded quarterly, for January to March 2027. The government reviews it every quarter."),
    ("Can I withdraw an RD before maturity?", "Yes, usually with a lower interest rate as a penalty. Post office RDs allow premature closure after 3 years."),
    ("Is RD interest taxable?", "Yes. It is taxed at your slab rate, and banks deduct TDS once yearly interest crosses the threshold."),
]

# ---------------------------------------------------------------------------
PAGES_CONTENT["ppf-calculator"] = """
<h2>What is PPF?</h2>
<p>The Public Provident Fund is a government-backed savings scheme with a 15-year lock-in. You can deposit between ₹500 and ₹1.5 lakh in each financial year. The interest rate is set by the government every quarter and is 7.10% for January to March 2027.</p>
<h2>How PPF interest works</h2>
<p>Interest is calculated every month on the lowest balance between the 5th and the last day of the month, and is added to your account once a year on 31 March. That's why depositing before the 5th of April gives you interest for the whole year. The calculator assumes you deposit at the start of each year.</p>
<h3>Worked example</h3>
<p>Investing the full ₹1.5 lakh every year for 15 years at 7.10% builds about <b>₹40.68 lakh</b>. You invest ₹22.5 lakh and earn about ₹18.2 lakh in tax-free interest.</p>
<!--ad-->
<h2>Tax benefits</h2>
<p>PPF has "exempt-exempt-exempt" status: deposits qualify for the Section 80C deduction under the old regime, and both the interest and the maturity amount are tax-free under either regime.</p>
<h2>After 15 years</h2>
<p>You can extend the account in blocks of 5 years, with or without fresh deposits. Choose 20, 25 or more years above to see how an extension adds to the final amount. Partial withdrawals are allowed from the 7th year, and loans against the balance from the 3rd to the 6th year.</p>
"""
FAQS["ppf-calculator"] = [
    ("What is the PPF interest rate now?", "7.10% a year for January to March 2027, compounded yearly. It has been unchanged for several quarters."),
    ("Can I have more than one PPF account?", "No. Each person can hold only one PPF account, though you can open one for a minor child as guardian. Combined deposits in both still count toward the ₹1.5 lakh limit."),
    ("What happens if I miss a yearly deposit?", "The account becomes inactive. You can revive it by paying ₹50 for each year missed plus the minimum ₹500 deposit for those years."),
    ("Does the PPF rate stay fixed for 15 years?", "No. The rate can change every quarter, and your whole balance earns whatever rate applies at the time."),
]

# ---------------------------------------------------------------------------
PAGES_CONTENT["income-tax-calculator"] = """
<h2>Tax slabs for FY 2026-27 (AY 2027-28)</h2>
<p>The Union Budget 2026 kept the slab rates unchanged, so the rates below apply from 1 April 2026 to 31 March 2027. The new regime is the default; you have to choose the old regime if you want it.</p>
<h3>New tax regime</h3>
<div class="table-wrap"><table class="data"><thead><tr><th>Taxable income</th><th>Rate</th></tr></thead><tbody>
<tr><td>Up to ₹4 lakh</td><td>Nil</td></tr><tr><td>₹4 lakh – ₹8 lakh</td><td>5%</td></tr><tr><td>₹8 lakh – ₹12 lakh</td><td>10%</td></tr>
<tr><td>₹12 lakh – ₹16 lakh</td><td>15%</td></tr><tr><td>₹16 lakh – ₹20 lakh</td><td>20%</td></tr><tr><td>₹20 lakh – ₹24 lakh</td><td>25%</td></tr><tr><td>Above ₹24 lakh</td><td>30%</td></tr>
</tbody></table></div>
<p>A rebate of up to ₹60,000 makes taxable income up to ₹12 lakh tax-free. With the ₹75,000 standard deduction, a salary of up to ₹12.75 lakh pays no tax. Just above ₹12 lakh, marginal relief makes sure the tax is never more than the income above ₹12 lakh.</p>
<h3>Old tax regime</h3>
<div class="table-wrap"><table class="data"><thead><tr><th>Taxable income</th><th>Below 60</th><th>60 to 79</th><th>80 and above</th></tr></thead><tbody>
<tr><td>Up to ₹2.5 lakh</td><td>Nil</td><td>Nil</td><td>Nil</td></tr><tr><td>₹2.5 lakh – ₹3 lakh</td><td>5%</td><td>Nil</td><td>Nil</td></tr>
<tr><td>₹3 lakh – ₹5 lakh</td><td>5%</td><td>5%</td><td>Nil</td></tr><tr><td>₹5 lakh – ₹10 lakh</td><td>20%</td><td>20%</td><td>20%</td></tr><tr><td>Above ₹10 lakh</td><td>30%</td><td>30%</td><td>30%</td></tr>
</tbody></table></div>
<p>The old regime has a ₹50,000 standard deduction and a rebate of up to ₹12,500 when taxable income is ₹5 lakh or less, but allows deductions such as 80C, 80D, HRA and home loan interest.</p>
<!--ad-->
<h3>Worked example</h3>
<p>Salary of ₹15 lakh, with ₹1.5 lakh in 80C investments and ₹25,000 health insurance. New regime: taxable income ₹14.25 lakh, tax ₹93,750 plus 4% cess, total <b>₹97,500</b>. Old regime: taxable income ₹12.75 lakh, total tax ₹2,02,800. The new regime saves about ₹1.05 lakh.</p>
<h2>Surcharge and cess</h2>
<p>A surcharge applies above ₹50 lakh: 10% up to ₹1 crore, 15% up to ₹2 crore and 25% above that (the old regime goes up to 37% above ₹5 crore). A 4% health and education cess is added to the tax and surcharge. The calculator applies marginal relief at each surcharge threshold.</p>
<h2>What this calculator doesn't cover</h2>
<p>It is built for resident individuals with salary and regular income. Capital gains taxed at special rates, business income under presumptive schemes, agricultural income and NRI rules aren't included. The new Income-tax Act, 2025 took effect on 1 April 2026 and renumbered many sections; the familiar names (80C, 80D) are used here because that's how most people know them. Check with a chartered accountant for complex cases.</p>
"""
FAQS["income-tax-calculator"] = [
    ("Which tax regime is better for me?", "If your deductions such as 80C, 80D, HRA and home loan interest add up to a large amount, the old regime may save more. For most people with fewer deductions, especially with income up to ₹12.75 lakh, the new regime is cheaper. The calculator compares both."),
    ("Is income up to ₹12 lakh tax-free?", "Under the new regime, yes: taxable income up to ₹12 lakh pays no tax because of the rebate. Salaried people also get the ₹75,000 standard deduction, so a salary up to ₹12.75 lakh is tax-free."),
    ("Can salaried people switch regimes every year?", "Yes. Salaried individuals without business income can choose the regime every year when filing the return."),
    ("Does the ₹12 lakh rebate apply to capital gains?", "No. The rebate does not apply to income taxed at special rates, such as certain capital gains. This calculator doesn't include special-rate income."),
    ("What is the standard deduction for FY 2026-27?", "₹75,000 under the new regime and ₹50,000 under the old regime, for salaried employees and pensioners."),
]

# ---------------------------------------------------------------------------
PAGES_CONTENT["interest-rates"] = """
<h2>How these rates affect you</h2>
<p><b>The repo rate</b> is what banks pay to borrow short-term from the RBI. Most floating-rate home and personal loans are linked to it, so a rise in the repo rate usually means a higher EMI or a longer tenure within a few weeks.</p>
<p><b>Small savings rates</b> for PPF, Sukanya Samriddhi, SCSS, NSC and post office deposits are set by the government every quarter.</p>
<p><b>Bank FD and loan rates</b> are set by each bank and change often. The figures here are the highest card rates or starting rates for retail customers; your actual rate depends on the tenure, amount and your credit profile.</p>
<p>We update this page after every RBI policy decision and quarterly small savings announcement. Always confirm with the bank or post office before you invest or borrow.</p>
"""

# ---------------------------------------------------------------------------
PAGES_CONTENT["about"] = """
<p>{site_name} is a free set of finance calculators for India. It answers the questions people ask before a big money decision: what will this EMI be, how much will my SIP grow to, which tax regime should I pick, how much does prepaying my loan save.</p>
<h2>Why we built it</h2>
<p>Many finance calculators are built to collect your phone number or sell you a product. We wanted calculators that are fast, honest and private: no sign-up, no pop-ups asking for your details, and every calculation running inside your own browser.</p>
<h2>How we keep it accurate</h2>
<ul>
  <li>The formulas are the standard ones used by banks, fund houses and the Income Tax Department, and each calculator page explains its formula with a worked example.</li>
  <li>Interest rates and tax slabs come from official sources such as the Reserve Bank of India and the Ministry of Finance, or from banks' published rates. Each figure shows the date it applies from and a link to its source.</li>
  <li>We review rates after every RBI policy meeting and every quarterly small savings announcement.</li>
</ul>
<p>If you find a mistake, please <a href="../contact/">tell us</a>. We fix errors quickly.</p>
<h2>Who runs {site_name}</h2>
<p>{site_name} is built and maintained by the {owner}, based in {city}.</p>
<h2>How the site is funded</h2>
<p>{site_name} is free to use. We show ads from Google AdSense and may include links to partner products, which can earn us a commission at no cost to you. Partner links are always labelled, and they never change how a calculator works or what result it shows.</p>
"""

PAGES_CONTENT["contact"] = """
<p>Found an error, want a new calculator, or interested in partnering with {site_name}? Write to us and we'll reply within a few working days. Every message is read by the {owner}, who build and maintain the site.</p>
<p>Email: <a href="mailto:{contact_email}">{contact_email}</a></p>
<h2>What to write to us about</h2>
<ul>
  <li><b>A result that looks wrong.</b> Tell us the page and the numbers you entered (the "Share result" link captures them), and what you expected. We check every report against the formula and fix confirmed errors, usually within a day or two.</li>
  <li><b>An outdated rate or tax rule.</b> If a bank, the RBI or the Income Tax Department has changed something we show, send us the link to the official notice.</li>
  <li><b>A calculator or guide you'd like.</b> Requests decide what we build next.</li>
  <li><b>Partnerships and press.</b> We're open to working with banks, fund houses and publishers, but partners never influence a calculator's result. See <a href="../about/">how the site is funded</a>.</li>
</ul>
<h2>Send a message</h2>
<form class="form" id="contact-form" action="{form_action}" method="post">
  <input type="hidden" name="_subject" value="New message from the Rupify contact form">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="_next" value="{site_url}/contact/?sent=1">
  <input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
  <label>Your name<input name="name" autocomplete="name" required maxlength="100"></label>
  <label>Your email<input name="email" type="email" autocomplete="email" required maxlength="200"></label>
  <label>Message<textarea name="message" required maxlength="5000"></textarea></label>
  <button class="btn btn-primary" type="submit">Send message</button>
  <p class="form-status" id="form-status" role="status" aria-live="polite"></p>
</form>
<p class="muted" style="font-size:.88rem;margin-top:1.5em">Please don't send account numbers, PAN, Aadhaar or other personal financial details. We can't give personal investment or tax advice.</p>
"""

PAGES_CONTENT["privacy-policy"] = """
<p><b>Last updated: {today}</b></p>
<p>This policy explains what information {site_name} ("we", "us") collects when you use this website, and how it is used.</p>
<h2>Information you enter into calculators</h2>
<p>All calculations run in your browser. The amounts, rates and other values you enter are not sent to our servers or stored by us. When you use "Share result", your inputs are placed in the link so that anyone who opens it sees the same result; only share the link with people you choose.</p>
<h2>Information stored on your device</h2>
<p>We store your light or dark mode choice and your cookie choice in your browser's local storage so the site remembers them. You can clear them at any time from your browser settings.</p>
<h2>Advertising and cookies</h2>
<p>We use Google AdSense to show ads. Google and its partners use cookies and similar technologies to serve ads based on your previous visits to this and other websites.</p>
<ul>
  <li>Google's use of advertising cookies enables it and its partners to serve ads to you based on your visits to this site and/or other sites on the Internet.</li>
  <li>You can opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads" rel="noopener" target="_blank">Google Ads Settings</a>, or opt out of some third-party vendors' use of cookies at <a href="https://www.aboutads.info/choices/" rel="noopener" target="_blank">aboutads.info</a>.</li>
  <li>Learn more in <a href="https://policies.google.com/technologies/partner-sites" rel="noopener" target="_blank">How Google uses information from sites or apps that use its services</a>.</li>
</ul>
<p>Where required by law, such as for visitors from the European Economic Area, the UK or Switzerland, we ask for your consent before personalised ads are shown.</p>
<h2>Analytics and your cookie choice</h2>
<p>We use Google Analytics to understand which pages are visited and how the site performs. It collects information such as pages viewed, device type and approximate location, and does not identify you personally to us.</p>
<p>On your first visit we ask whether you accept cookies. Until you accept, Google Analytics and Google's advertising tags run in a cookieless mode: they don't store anything on your device, and Google may only receive basic, anonymous signals such as a page being viewed. If you decline, that stays the case. We remember your choice in your browser's local storage, and you can change it at any time with the "Cookie settings" link at the bottom of every page.</p>
<h2>Partner links</h2>
<p>Some pages contain labelled links to partner websites. If you click one, the partner may set its own cookies and its own privacy policy applies.</p>
<h2>Contact form and email</h2>
<p>If you write to us, we use your name, email address and message only to reply to you, and we don't sell or share them. Messages sent through the contact form are delivered to our inbox by FormSubmit (formsubmit.co), an email-forwarding service.</p>
<h2>Children</h2>
<p>{site_name} is meant for adults and does not knowingly collect information from children.</p>
<h2>Your rights</h2>
<p>You can ask us to access or delete any information you have sent us by email, in line with applicable Indian law including the Digital Personal Data Protection Act, 2023.</p>
<h2>Changes</h2>
<p>We may update this policy. The date at the top shows when it last changed.</p>
<h2>Contact</h2>
<p>Questions about this policy: <a href="mailto:{contact_email}">{contact_email}</a></p>
"""

PAGES_CONTENT["disclaimer"] = """
<p><b>Last updated: {today}</b></p>
<h2>Estimates, not advice</h2>
<p>The calculators and articles on {site_name} are for general information and planning. They are not financial, investment, tax or legal advice, and we are not a SEBI-registered investment adviser, a bank or a chartered accountant. Speak to a qualified professional before making decisions.</p>
<h2>Accuracy of results</h2>
<p>Results depend on the numbers you enter and on simplified assumptions, such as a constant rate of return or interest rate. Actual returns, EMIs and tax can differ because of market movements, rate changes, rounding, fees, charges and your individual circumstances. Mutual fund investments are subject to market risks.</p>
<h2>Interest rates and tax rules</h2>
<p>Rates and tax rules shown on this site were checked on the dates stated next to them and may have changed since. Always confirm the current figures with the bank, the post office, the RBI or the Income Tax Department.</p>
<h2>Advertising and partner links</h2>
<p>{site_name} shows ads and may contain partner links that earn us a commission. We do not endorse any advertiser or partner, and their products are governed by their own terms.</p>
<h2>Limitation of liability</h2>
<p>We work to keep everything correct but cannot guarantee it. {site_name} is not responsible for any loss arising from the use of this website or reliance on its results.</p>
"""

PAGES_CONTENT["terms"] = """
<p><b>Last updated: {today}</b></p>
<p>By using {site_name} you agree to these terms.</p>
<h2>Use of the site</h2>
<p>You may use the calculators and content for personal, non-commercial purposes. Don't copy large parts of the site, scrape it automatically or try to disrupt it.</p>
<h2>No advice</h2>
<p>Everything on {site_name} is general information. Please read our <a href="../disclaimer/">disclaimer</a>.</p>
<h2>Third-party links and ads</h2>
<p>Ads and partner links lead to websites we don't control. Your use of those sites is governed by their own terms and privacy policies.</p>
<h2>Intellectual property</h2>
<p>The design, text and code of {site_name} belong to us unless stated otherwise.</p>
<h2>Changes</h2>
<p>We may change these terms or the site at any time. Continued use means you accept the updated terms.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of India, and courts in {city} have jurisdiction.</p>
<h2>Contact</h2>
<p><a href="mailto:{contact_email}">{contact_email}</a></p>
"""

# ---------------------------------------------------------------------------
PAGES_CONTENT["in-hand-salary-calculator"] = """
<h2>In hand salary for ₹3 lakh to ₹50 lakh CTC</h2>
<p>Find your CTC in the first column. The next two columns show the monthly pay that reaches your bank, depending on how your employer works out PF: on your full basic pay, or only on ₹25,000 a month, which is the legal limit.</p>
<!--in-hand-table-->
<p class="muted" style="font-size:.9rem">*Income tax when PF is on full basic. New tax regime, FY 2026-27. Basic pay is 50% of CTC, the employer's PF and gratuity are inside the CTC, there is no variable pay, and professional tax is at Telangana rates (₹200 a month for most salaries). ESI is counted up to ₹5 lakh CTC. Change any of these in the calculator above.</p>

<h2>What is the in hand salary for ₹12 lakh CTC?</h2>
<p>About <b>₹85,396 a month</b> if PF is on your full basic pay, or <b>₹91,396</b> if PF is limited to ₹25,000. Here is the first case, step by step:</p>
<ol>
  <li><b>CTC:</b> ₹12,00,000 a year, with basic pay of ₹50,000 a month.</li>
  <li><b>Take out what your employer pays on your behalf:</b> PF of ₹72,000 (12% of basic) and gratuity of ₹28,846. That leaves a gross salary of ₹10,99,154, or ₹91,596 a month.</li>
  <li><b>Take out your own PF and professional tax:</b> ₹6,000 and ₹200 a month.</li>
  <li><b>Income tax:</b> nil. After the ₹75,000 standard deduction, taxable income is ₹10,24,154, which is under the ₹12 lakh limit for the rebate.</li>
  <li><b>In hand:</b> ₹91,596 − ₹6,000 − ₹200 = <b>₹85,396</b> a month.</li>
</ol>
<!--ad-->
<h2>Why in hand pay is lower than CTC</h2>
<p>CTC (cost to company) is everything your employer spends on you, not what you are paid. These parts make the difference:</p>
<ul>
  <li><b>Employer's PF.</b> 12% of your PF wages. It is your money, but it goes to your EPF and pension accounts.</li>
  <li><b>Your own PF.</b> Another 12%, taken from your gross salary.</li>
  <li><b>Gratuity.</b> About 4.81% of basic pay. Many employers show it inside CTC, but you get it only when you leave after enough years of service.</li>
  <li><b>Variable pay.</b> A bonus is usually paid once or twice a year and depends on results, so the calculator keeps it out of the monthly figure.</li>
  <li><b>Professional tax and income tax.</b> Your employer deducts both before paying you.</li>
  <li><b>ESI.</b> If your PF wages are ₹21,000 a month or less and your employer is covered, you pay 0.75% and your employer pays 3.25%.</li>
</ul>

<h2>Same CTC, different in hand pay</h2>
<p>Two people with the same CTC can take home different amounts because of PF. Since 17 September 2026 the PF wage ceiling is ₹25,000 a month, up from ₹15,000. Above that, an employer may keep PF to ₹3,000 a month from each side or pay 12% on full basic. Ask HR which one applies, or look at the PF line in your offer letter.</p>
<div class="note"><strong>Labour code rule:</strong> if basic pay plus DA is less than half of your total pay, the shortfall is added back before PF, ESI and gratuity are worked out. The calculator does this when you set basic pay below 50%.</div>

<h2>Professional tax by state</h2>
<p>This is a small state tax on salaries, never more than ₹2,500 a year. These are the rates the calculator uses:</p>
<div class="table-wrap" style="max-height:none"><table class="data"><thead><tr><th>State</th><th>No tax up to (a month)</th><th>Highest tax a year</th></tr></thead><tbody>
<tr><td>Andhra Pradesh, Telangana</td><td>₹15,000</td><td>₹2,400</td></tr>
<tr><td>Gujarat</td><td>Below ₹12,000</td><td>₹2,400</td></tr>
<tr><td>Karnataka</td><td>Below ₹25,000</td><td>₹2,500</td></tr>
<tr><td>Madhya Pradesh</td><td>₹18,750</td><td>₹2,500</td></tr>
<tr><td>Maharashtra, men</td><td>₹7,500</td><td>₹2,500</td></tr>
<tr><td>Maharashtra, women</td><td>₹25,000</td><td>₹2,500</td></tr>
<tr><td>Tamil Nadu (Chennai)</td><td>₹3,500</td><td>₹2,500</td></tr>
<tr><td>West Bengal, from October 2026</td><td>₹20,000</td><td>₹2,496</td></tr>
</tbody></table></div>
<p>Delhi, Haryana, Rajasthan and Uttar Pradesh don't charge it, and Odisha stopped from April 2026. The calculator spreads the yearly amount evenly. Your payslip can differ a little by month: Karnataka and Maharashtra take ₹300 in February, and Chennai collects twice a year. For any other state, choose "Other" and enter the yearly amount from your payslip.</p>

<h2>What this calculator doesn't cover</h2>
<p>It assumes you are under 60, a resident of India, work the whole year in one job and have no other income. Overtime, arrears, leave without pay, company loans and taxable perks such as a car or shares aren't included. Employers spread income tax over the year in their own way, so a single month can differ. For a full comparison of the two regimes, use the <a href="../income-tax-calculator/">income tax calculator</a>.</p>
"""
FAQS["in-hand-salary-calculator"] = [
    ("How do I calculate in hand salary from CTC?", "Take away the employer's PF, gratuity, variable pay and insurance from your CTC to get gross salary. Then take away your own PF, professional tax and income tax. Divide what is left by 12."),
    ("What is the in hand salary for 6 lakh CTC?", "About @@A6@@ a month. Basic pay of ₹25,000 is exactly at the PF limit, so both ways of working out PF give the same result, and there is no income tax under the new regime."),
    ("What is the in hand salary for 20 lakh CTC?", "About @@A20@@ a month if PF is on full basic pay, or @@B20@@ if PF is limited to ₹25,000 a month, under the new tax regime."),
    ("Up to what CTC is there no income tax?", "Under the new regime, a salary of ₹12.75 lakh is tax-free. CTC also includes the employer's PF and gratuity, so a CTC of up to about ₹@@T@@ lakh has no income tax when basic is half of CTC and PF is on full basic."),
    ("Can I ask my employer to reduce PF and pay me more?", "PF is usually compulsory on wages up to ₹25,000 a month. If your PF is worked out on a higher basic, some employers let you choose the limit when you join. You take home more now but save less for retirement."),
    ("Is professional tax deducted under the new regime?", "You still pay it, but it doesn't reduce your taxable income under the new regime. Under the old regime it does."),
]

# ---------------------------------------------------------------------------
PAGES_CONTENT["epf-calculator"] = """
<h2>How EPF works</h2>
<p>If you work for a company with 20 or more employees, 12% of your basic pay plus dearness allowance (DA) goes into the Employees' Provident Fund every month. Your employer adds 12% too, but it's split: <b>8.33% of wages up to ₹25,000</b> (so at most ₹2,083 a month) goes to the Employees' Pension Scheme (EPS), and the rest goes to your EPF account. EPFO pays interest on the balance every year; the rate for FY 2025-26 is <b>8.25%</b>.</p>
<div class="note"><strong>New from 17 September 2026:</strong> the EPF wage ceiling rose from ₹15,000 to ₹25,000 a month. Mandatory contributions and the EPS share are now worked out on wages up to ₹25,000. Many larger employers still contribute 12% on your full basic pay; untick the option above if yours caps it at the ceiling.</div>

<h2>How this calculator works</h2>
<p>It adds your share and your employer's EPF share every month, calculates interest monthly on the running balance at the rate you enter, and adds it once a year, the way EPFO credits it. Your basic pay rises each year by the increment you choose.</p>
<h3>Worked example</h3>
<p>Age 28, basic plus DA ₹40,000 a month, ₹2 lakh already in EPF, 7% yearly raises, 8.25% interest, retiring at 58. Your employer pays 12% on full basic. Over 30 years the EPF balance grows to roughly <b>₹2.96 crore</b>, and nearly two-thirds of it is interest.</p>
<!--ad-->
<h2>Tax on EPF</h2>
<ul>
  <li>Your contribution counts toward the Section 80C limit under the old regime.</li>
  <li>Interest is tax-free, except interest on your own contributions above ₹2.5 lakh a year (₹5 lakh if your employer doesn't contribute), which is taxed every year.</li>
  <li>Withdrawals after 5 years of continuous service are tax-free.</li>
</ul>
<h2>EPS pension is separate</h2>
<p>The part that goes to EPS doesn't build a balance you can see in this calculator. It pays a monthly pension from age 58 if you complete 10 years of service, based on your pensionable salary and years of service.</p>
"""
FAQS["epf-calculator"] = [
    ("What is the EPF interest rate now?", "8.25% a year for FY 2025-26, the same as the previous two years. EPFO usually announces the next year's rate around February or March."),
    ("How much of my employer's 12% goes to EPF?", "Your employer's 12% is split: 8.33% of wages up to ₹25,000 (at most ₹2,083 a month) goes to the pension scheme, and the rest goes to your EPF account."),
    ("Can I contribute more than 12%?", "Yes, through the Voluntary Provident Fund (VPF), up to 100% of basic plus DA. It earns the same interest rate. Your employer doesn't have to match it."),
    ("Is EPF interest taxable?", "Interest on your own contributions above ₹2.5 lakh a year is taxable every year. Interest within that limit stays tax-free."),
    ("When can I withdraw my EPF?", "In full when you retire at 55 or later. If you leave your job before that, you can take out most of the balance straight away, but 25% of the contributions and interest stays in the account until you have been out of EPF-covered work for 12 months in a row. While working, you can make partial withdrawals after 12 months of membership, for illness, education, marriage, a house or special circumstances, as long as that 25% stays in. In November 2026 EPFO's board approved cutting the 25% to 10% and the 12 months to two, but those changes apply only once the government notifies them."),
]

PAGES_CONTENT["nps-calculator"] = """
<h2>What is NPS?</h2>
<p>The National Pension System is a low-cost retirement scheme regulated by PFRDA. Your money is invested in a mix of equity, corporate bonds and government bonds that you choose, and it stays invested until you retire.</p>
<h2>What you get at retirement</h2>
<p>Under the rules updated in December 2025, non-government subscribers (All Citizen and corporate NPS) can take <b>up to 80% of the corpus as a lump sum</b> at normal exit. The rest, at least 20%, must buy an annuity, which pays a monthly pension for life. If your corpus is ₹12 lakh or less, you have more flexible options, including taking more as a lump sum. Government employees follow separate rules.</p>
<div class="formula">Monthly pension ≈ annuity amount × annuity rate ÷ 12</div>
<h3>Worked example</h3>
<p>Start at 30 with ₹5,000 a month, raise it 5% a year, and assume 10% returns until 60. The corpus comes to roughly <b>₹1.8 crore</b>. Taking 80% as a lump sum (about ₹1.44 crore) leaves about ₹36 lakh for an annuity, which at 6% pays around ₹18,000 a month.</p>
<!--ad-->
<h2>Tax benefits</h2>
<ul>
  <li><b>Old regime:</b> your contributions qualify under 80C (within ₹1.5 lakh), plus an extra ₹50,000 under 80CCD(1B).</li>
  <li><b>Both regimes:</b> your employer's contribution is deductible under 80CCD(2), up to 14% of basic pay in the new regime.</li>
  <li><b>At retirement:</b> up to 60% of the corpus withdrawn as a lump sum has been tax-free; check how any amount above that is taxed when you retire. Annuity income is taxed as your income each year.</li>
</ul>
<h2>Choosing a return</h2>
<p>With more equity (up to 75% in active choice, and higher in some newer options), long-term returns have typically been higher but more volatile. A cautious planning range is 8–10% a year. Annuity rates are fixed when you buy the annuity and are usually 5.5–7%.</p>
"""
FAQS["nps-calculator"] = [
    ("How much can I withdraw from NPS at 60?", "Non-government subscribers can withdraw up to 80% of the corpus as a lump sum if it's above ₹12 lakh, and must use at least 20% to buy an annuity. Smaller corpuses have more flexible options."),
    ("Is NPS better than PPF?", "NPS can invest in equity, so it can grow faster over decades, but returns aren't guaranteed. PPF gives a fixed government-set rate and fully tax-free maturity. Many people use both."),
    ("Can I withdraw from NPS before retirement?", "Partial withdrawals are allowed for specific needs such as children's education, marriage, buying a house or medical treatment, subject to PFRDA limits."),
    ("What is the minimum NPS contribution?", "₹500 to open a Tier I account and ₹1,000 a year to keep it active."),
]

PAGES_CONTENT["gratuity-calculator"] = """
<h2>What is gratuity?</h2>
<p>Gratuity is a lump sum your employer pays when you leave, retire or are laid off, as a reward for long service. It is governed by the Code on Social Security, 2020, which replaced the Payment of Gratuity Act from 21 November 2025.</p>
<h2>The formula</h2>
<div class="formula">Gratuity = 15 × last monthly wages × years of service ÷ 26</div>
<p><b>Wages</b> means basic pay plus dearness allowance. The 26 stands for working days in a month. If your employer isn't covered by the law, many follow a similar policy using 30 days, which gives a smaller amount. For covered employers, a final part-year of more than six months counts as a full year.</p>
<div class="note"><strong>New labour code rule:</strong> wages must be at least 50% of your total pay. If your basic plus DA is less than half, the shortfall is added back for gratuity. Enter your total monthly pay above to apply this.</div>
<h3>Worked example</h3>
<p>Basic plus DA of ₹50,000 a month and 10 years of service: 15 × 50,000 × 10 ÷ 26 = <b>₹2,88,462</b>.</p>
<!--ad-->
<h2>Who is eligible</h2>
<ul>
  <li><b>Permanent employees:</b> after five years of continuous service. Courts have accepted 4 years and 240 days. The five-year condition doesn't apply on death or disability.</li>
  <li><b>Fixed-term employees:</b> after one year of service under the contract, paid in proportion to the time worked.</li>
</ul>
<h2>Limit and tax</h2>
<p>The maximum gratuity under the law is ₹20 lakh. For private-sector employees, gratuity up to ₹20 lakh in a lifetime is tax-free; anything above is taxed as salary. Government employees' gratuity is fully exempt.</p>
"""
FAQS["gratuity-calculator"] = [
    ("Can I get gratuity after 1 year?", "Only if you are a fixed-term employee under the new labour codes. Permanent employees still need five years of continuous service, except in case of death or disability."),
    ("Is gratuity calculated on basic or CTC?", "On wages, meaning basic pay plus dearness allowance. Under the new labour codes, if those are less than half your total pay, the shortfall is added back."),
    ("What is the maximum gratuity?", "₹20 lakh. Amounts above that aren't required by law, and any extra your employer pays is taxable."),
    ("How long does my employer have to pay?", "Within 30 days of it becoming payable. Delays attract simple interest."),
]

PAGES_CONTENT["retirement-calculator"] = """
<h2>How much do you need to retire?</h2>
<p>This calculator answers two questions: how big a corpus you need on the day you retire, and how much to invest every month until then to build it.</p>
<ol>
  <li><b>Inflate your expenses.</b> Today's monthly spending grows at the inflation rate until you retire.</li>
  <li><b>Fund every year of retirement.</b> The corpus must pay those expenses, still rising with inflation, until your planning age, while the remaining money earns your post-retirement return.</li>
  <li><b>Subtract what you already have.</b> Your current savings grow at the pre-retirement return; the SIP covers the rest.</li>
</ol>
<div class="formula">Corpus = first-year expenses × [1 − ((1 + inflation) ÷ (1 + return))<sup>years</sup>] ÷ (return − inflation) × (1 + return)</div>
<h3>Worked example</h3>
<p>Age 30, spending ₹50,000 a month, ₹5 lakh saved, retiring at 60 and planning to age 85, with 6% inflation, 11% returns before retirement and 7% after. Your expenses at 60 will be about ₹2.87 lakh a month, and you need a corpus of roughly <b>₹7.7 crore</b>. Your ₹5 lakh grows to about ₹1.34 crore by then, and a SIP of about ₹22,500 a month covers the rest.</p>
<!--ad-->
<h2>What is FIRE?</h2>
<p>FIRE stands for Financial Independence, Retire Early. The idea is to save aggressively so your investments cover your expenses well before 60. A common rule of thumb abroad is 25 times annual expenses, but with India's higher inflation and longer early retirements, many planners suggest <b>30 to 35 times</b>. Set the retirement age to 40 or 45 above to see your FIRE number.</p>
<h2>Make the plan safer</h2>
<ul>
  <li><b>Plan to age 85 or 90.</b> Running out of money at 80 is the risk to avoid.</li>
  <li><b>Use cautious returns.</b> After retiring, most people hold more fixed income, so 6–8% is realistic.</li>
  <li><b>Add health costs.</b> Medical inflation in India runs higher than general inflation. Keep separate health insurance.</li>
  <li><b>Count EPF, PPF and NPS</b> in your current savings. Try the <a href="../epf-calculator/">EPF</a> and <a href="../nps-calculator/">NPS</a> calculators.</li>
</ul>
"""
FAQS["retirement-calculator"] = [
    ("How much money do I need to retire in India?", "It depends on your expenses, inflation and how long retirement lasts. As a rough guide, many planners suggest 25 to 35 times your annual expenses at the time you retire. The calculator works out the exact figure from your numbers."),
    ("What inflation rate should I use?", "6% is a common planning figure for India. Use 7% if you want a more cautious plan."),
    ("Does this include EPF and NPS?", "Add your current EPF, NPS, PPF and investment balances in 'Savings you have now'. Future contributions to them reduce the SIP you need."),
    ("What return should I assume after retirement?", "Most retirees move toward safer investments, so 6–8% a year is a realistic range."),
]

# ---------------------------------------------------------------------------
PAGES_CONTENT["sukanya-samriddhi-calculator"] = """
<h2>What is Sukanya Samriddhi Yojana?</h2>
<p>Sukanya Samriddhi Yojana (SSY) is a government-backed savings scheme for a girl child, part of the Beti Bachao Beti Padhao campaign. A parent or legal guardian can open the account at a post office or an authorised bank any time before the girl turns 10. It pays one of the highest rates among small savings schemes: 8.20% a year for January to March 2027.</p>
<h2>How the account works</h2>
<ul>
  <li><b>Deposits:</b> at least ₹250 and at most ₹1.5 lakh in each financial year, in one go or in parts.</li>
  <li><b>Deposit period:</b> 15 years from the date you open the account.</li>
  <li><b>Maturity:</b> 21 years from opening. For the last 6 years you deposit nothing, but the balance keeps earning interest.</li>
  <li><b>How many accounts:</b> one per girl, and up to two per family (three if twins or triplets are born second).</li>
</ul>
<h2>How SSY interest is calculated</h2>
<p>Interest is worked out every month on the lowest balance between the 5th and the end of the month, and added to the account once a year. So a deposit made by the 5th of April earns interest for the whole year. For yearly deposits, the calculator assumes you deposit at the start of each year and compounds yearly:</p>
<div class="formula">Balance at year end = (Opening balance + Deposit) × (1 + r)</div>
<p>with no deposits from year 16 to year 21. For monthly deposits, it assumes you pay by the 5th of every month from April, so the April deposit earns 12 months of interest that year and the March deposit earns one. The rate is set by the government every quarter, and the whole balance earns whatever rate applies at the time, so the final amount will differ if the rate changes.</p>
<h3>Worked example</h3>
<p>Depositing the full ₹12,500 a month for 15 years at 8.20% builds about <b>₹69.33 lakh</b> at maturity. If you pay the same ₹1.5 lakh once a year instead, at the start of each year, it builds about <b>₹71.82 lakh</b>. You put in ₹22.5 lakh and earn about ₹49.3 lakh in tax-free interest; more than two-thirds of the final amount is interest, because the money keeps compounding for 6 years after your last deposit. At ₹50,000 a year the account matures at about ₹23.94 lakh.</p>
<h2>Monthly deposits: ₹1,000 to ₹10,000 a month</h2>
<p>What the account pays at maturity, 21 years after opening, if you deposit the same amount every month for 15 years and the rate stays at <!--ssy-rate-->:</p>
<!--ssy-monthly-table-->
<!--ad-->
<h2>Tax benefits</h2>
<p>SSY has "exempt-exempt-exempt" status. Deposits qualify for the Section 80C deduction of up to ₹1.5 lakh under the old tax regime, and the interest and maturity amount are tax-free under either regime.</p>
<h2>Withdrawals and early closure</h2>
<p>Once she turns 18, or passes class 10, up to 50% of the balance at the end of the previous financial year can be withdrawn for her higher education. The account can also be closed early for her marriage after 18, and in cases such as the death of the account holder or extreme hardship. Otherwise the money stays in until maturity.</p>
<h2>SSY or PPF for your daughter?</h2>
<p>Both are tax-free and government-backed. SSY pays more (8.20% against 7.10% for PPF this quarter) and you deposit for only 15 years, but the money is meant for her education and marriage. PPF is in your own name and is more flexible. Many parents use SSY for their daughter's goals and PPF for their own retirement; deposits in both together share the same ₹1.5 lakh 80C limit. Compare with the <a href="../ppf-calculator/">PPF calculator</a>.</p>
"""
FAQS["sukanya-samriddhi-calculator"] = [
    ("What is the Sukanya Samriddhi interest rate now?", "8.20% a year for January to March 2027, compounded yearly. The government reviews it every quarter."),
    ("Where can I open a Sukanya Samriddhi account, and is the rate the same everywhere?", "You can open it at a post office or at any public sector bank: State Bank of India (SBI), Bank of Baroda, Bank of India, Bank of Maharashtra, Canara Bank, Central Bank of India, Indian Bank, Indian Overseas Bank, Punjab & Sind Bank, Punjab National Bank, UCO Bank and Union Bank of India. Among private banks, Axis Bank, HDFC Bank, ICICI Bank and IDBI Bank are authorised. The government sets the interest rate, so it is the same at all of them. Check with the branch before you visit."),
    ("How long do I have to deposit in Sukanya Samriddhi?", "For 15 years from the date you open the account. It matures 21 years from opening, and keeps earning interest for the 6 years in between."),
    ("Up to what age can I open an SSY account?", "Until your daughter turns 10. Opening it as early as possible gives the deposits more years to compound before she needs the money."),
    ("What if I miss a yearly deposit?", "The account goes into default. You can revive it by paying the minimum ₹250 for each missed year plus a ₹50 penalty per year."),
    ("Is Sukanya Samriddhi maturity taxable?", "No. Deposits get the 80C deduction under the old regime, and both the interest and the maturity amount are tax-free."),
    ("Can I withdraw from SSY before 21 years?", "Up to 50% of the balance can be withdrawn for her higher education once she turns 18 or passes class 10. The account can also be closed early for her marriage after 18."),
]

# ---------------------------------------------------------------------------
PAGES_CONTENT["swp-calculator"] = """
<h2>What is an SWP?</h2>
<p>A Systematic Withdrawal Plan (SWP) pays you a fixed amount from a mutual fund every month by selling a few units each time. The rest of the money stays invested and keeps earning. It's how many retirees turn a lump sum into a monthly income, and it's the reverse of a SIP.</p>
<h2>How the calculator works</h2>
<p>Each month the balance earns one month's return, then your withdrawal is paid out:</p>
<div class="formula">Balance next month = Balance × (1 + r) − Withdrawal</div>
<p><b>r</b> is the yearly return ÷ 12 ÷ 100. If you raise the withdrawal every year to keep up with prices, the new amount applies from the 13th month, the 25th, and so on. The calculator stops when the money runs out.</p>
<h3>Worked example</h3>
<p>Say you invest ₹50 lakh at an expected 8% a year and withdraw ₹30,000 a month for 20 years. You take out ₹72 lakh in total and still have about <b>₹69.63 lakh</b> left, because ₹30,000 is less than the roughly ₹33,333 a month the money earns. Withdraw ₹40,000 instead and only about ₹10.73 lakh is left after 20 years.</p>
<p>Now raise the ₹30,000 by 5% each year to keep pace with prices. The money runs out after about <b>18 years 11 months</b>. Planning for rising expenses matters more than most people expect.</p>
<!--ad-->
<h2>Two numbers worth knowing</h2>
<ul>
  <li><b>The amount that keeps your capital intact:</b> the monthly return on your money. On ₹50 lakh at 8%, that's about ₹33,333 a month.</li>
  <li><b>The most a flat withdrawal can be</b> if you're happy to use up the whole amount over the period: about ₹41,822 a month for 20 years in the same example. It's the same formula as a loan EMI, with you as the lender.</li>
</ul>
<h2>How SWP withdrawals are taxed</h2>
<p>Each withdrawal is partly your own money coming back and partly gains, and only the gains are taxed. For equity funds, gains on units held over a year are long-term and taxed at 12.5% above ₹1.25 lakh of gains a year; units sold within a year are taxed at 20%. Gains from debt funds bought after 1 April 2023 are added to your income and taxed at your slab rate. Because only the gain portion is taxed, an SWP is often more tax-efficient than FD interest, which is taxed in full every year.</p>
<h2>Choosing a return to plan with</h2>
<p>Market returns aren't steady, and a fall in the early years hurts an SWP more than a SIP because you're selling units while prices are low. For income you depend on, plan with a cautious return (6–8% for a hybrid or debt-heavy portfolio), keep one to two years of withdrawals in a liquid fund or FD, and review the plan every year. To work out how big a corpus you need in the first place, use the <a href="../retirement-calculator/">retirement calculator</a>.</p>
"""
FAQS["swp-calculator"] = [
    ("How much can I withdraw monthly from ₹1 crore?", "At an 8% return, about ₹66,667 a month keeps the ₹1 crore intact. If you're fine using it all up over 25 years, a flat withdrawal of about ₹77,000 a month is possible. Enter your own numbers above to check."),
    ("Is SWP better than an FD for monthly income?", "An SWP from a debt or hybrid fund can be more tax-efficient, because only the gain in each withdrawal is taxed, whereas all FD interest is taxed at your slab rate every year. An FD's income is guaranteed, though, while fund returns can vary."),
    ("Does the SWP calculator account for market ups and downs?", "No. It assumes the same return every month. Real returns vary, and a fall in the early years can make the money run out sooner, so plan with a cautious return."),
    ("Can I change or stop an SWP?", "Yes. You can change the amount, pause or stop an SWP at any time through your fund house or platform, usually with no charge other than any exit load on units held for a short time."),
    ("Is there TDS on SWP withdrawals?", "Not for resident investors. You pay capital gains tax on the gain part of each withdrawal when you file your return."),
]

FAQS["interest-rates"] = [
    ("What is the RBI repo rate today?", "The repo rate is 6.00%. The RBI raised it by 0.50% on 4 December 2026, after a 0.25% rise on 7 October 2026. Before that it had been cut to 5.25% in December 2025."),
    ("How does a repo rate hike change my home loan EMI?", "Most floating-rate home loans from banks are linked to the repo rate, so the bank adds the hike to your rate, usually from the next reset date. On a ₹50 lakh, 20-year loan, a 0.50% rise adds about ₹1,600 a month to the EMI. Many banks keep the EMI the same and stretch the tenure instead unless you ask them to raise the EMI."),
    ("When will my bank pass on the repo rate hike?", "It depends on your loan agreement. Banks such as Bank of Baroda, PNB, Canara and Union Bank changed their lending rates on 5 December 2026 and SBI followed on 15 December, but existing loans usually move only on the reset date in your agreement, which can be monthly or once a quarter. Axis Bank, for example, resets repo-linked loans on the 25th of the last month of each quarter."),
    ("Will FD rates go up after the repo rate hike?", "Usually, but more slowly than loan rates. Banks raise deposit rates when they need more deposits, often a few weeks after a hike. If you expect rates to rise further, you can split your money into shorter FDs or several deposits that mature at different times."),
    ("Are small finance bank FDs safe?", "Small finance banks are licensed and regulated by the RBI, and their deposits are covered by DICGC insurance like any other bank. That cover is ₹5 lakh per depositor per bank, interest included. They are smaller than the big banks, so many people keep no more than ₹5 lakh in any one of them."),
    ("Why is my loan offer higher than the rate shown here?", "The rates here are each lender's published range. Where you fall in it depends mainly on your credit score, the loan amount, how much of the property's value you borrow, and your income. Borrowers with a credit score above 750 usually get the lowest rates."),
    ("When do PPF and Sukanya Samriddhi rates change?", "The government reviews small savings rates every quarter and announces the next quarter's rates near the end of the current one. The rates for April to June 2027 are due by 31 March 2027."),
]
