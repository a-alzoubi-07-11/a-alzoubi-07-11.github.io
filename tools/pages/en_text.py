"""English text for the en/ tool pages. Numbers mirror the AR/NL pages and their cited sources."""

_BASE = dict(lang='en', home='/nl/', home_t='Gids Nederland', tools='/en/tools.html', tools_t='Tools for life in the Netherlands',
             noscript='This calculator needs JavaScript.')

EN_PAGES = {
    'netto-salaris': dict(
        L=dict(_BASE, title='Net salary calculator Netherlands',
               page_title='Gross to net salary calculator Netherlands 2026 and 2027',
               desc='Enter your gross salary and instantly see your net pay per month and per year for 2026 or 2027, with Dutch income tax, tax credits and holiday pay, based on official Belastingdienst tables.',
               summary='Enter your <b>gross (bruto)</b> salary and see your <b>net pay per month</b> right away, including wage tax, the general tax credit, the employment tax credit and your holiday pay. Based on the Belastingdienst tables for 2026 and 2027. No account; everything is calculated on your device.',
               form_h='Calculate your net pay'),
        body='''
<section><h2>What does the calculator do?</h2>
<ol>
<li><b>Tax brackets:</b> 2027: up to € 39,337 a year 35.84%, then up to € 80,819 38.02%, above that 49.50%. (2026: 35.75% up to € 38,883, 37.56% up to € 78,426, 49.50% above.) The first bracket includes national insurance contributions.</li>
<li><b>General tax credit (algemene heffingskorting):</b> up to € 3,164 a year in 2027, lower as your income rises above € 30,910.</li>
<li><b>Employment tax credit (arbeidskorting):</b> up to € 5,791 a year in 2027 for people in work.</li>
<li>Net = gross minus (tax minus both credits).</li>
</ol>
<p>You only get the credits through your main job. Have a <b>second job</b>? Choose «second job»: more tax is withheld there, and you get the difference back through your tax return.</p>
</section>
<section><h2>Why can your payslip differ a little?</h2>
<ul>
<li><b>Pension:</b> many employers deduct a pension contribution from your gross pay. The calculator does not know yours; check your payslip.</li>
<li>The calculator works per <b>full year</b>; your employer withholds monthly using wage tax tables. A small difference is settled in your tax return.</li>
<li>It assumes you are under the AOW (state pension) age, have one job and no other deductions.</li>
</ul>
<p><b>See also:</b> <a href="/en/calculators/bezwaartermijn.html">Objection deadline calculator</a> · <a href="/nl/articles/dutch-payslip-explained.html">Payslip explained (Dutch)</a> · <a href="/nl/articles/ind-income-requirement-bruto-netto.html">IND income requirement (Dutch)</a></p>
</section>
''',
        faq=[
            ('How do I calculate net from gross salary in the Netherlands?', 'Enter your gross salary in the calculator above. It applies the official tax brackets and the general and employment tax credits for 2026 or 2027.'),
            ('Is holiday pay (vakantiegeld) included?', 'Yes, 8% of your gross salary. If you receive it in May, you see your monthly net pay and the net holiday pay separately.'),
            ('What changes between 2026 and 2027?', 'In 2027 the bracket limits are slightly higher (€ 39,337 and € 80,819), the general tax credit is € 3,164 and the employment tax credit up to € 5,791.'),
            ('Does the IND look at gross or net income?', 'At gross income (the sv-loon on your payslip), not net.'),
        ],
        ai='Reviewed by the publisher Ahmad Alzoubi. The result is an estimate based on the amounts you enter; the rates come from the Belastingdienst (see sources).',
    ),
    'bezwaartermijn': dict(
        L=dict(_BASE, title='Objection deadline calculator',
               page_title='Objection deadline calculator: last day for a bezwaar or appeal in the Netherlands',
               desc='Enter the date of the letter and instantly see the last day to file an objection (bezwaar) or appeal (beroep), including weekends and Dutch public holidays.',
               summary='Enter the <b>date of the letter</b> and see the <b>last day</b> to object right away, and how many days you have left. The standard period is <b>6 weeks</b>, starting the day after the date of the decision. If the last day falls on a Saturday, Sunday or public holiday, it moves to the next working day.',
               form_h='Calculate the deadline'),
        body='''
<section><h2>How is the deadline calculated?</h2>
<ol>
<li><b>6 weeks</b> for an objection (bezwaar) and for an appeal to court (beroep), under article 6:7 of the General Administrative Law Act (Awb).</li>
<li>The period starts <b>on the day after</b> the decision is sent; in practice the date printed on the letter (article 6:8 Awb).</li>
<li>If the last day is a <b>Saturday, Sunday or public holiday</b> (New Year's Day, Easter Monday, Ascension Day, Whit Monday, King's Day, 5 May, Christmas Day and Boxing Day), the period runs until the next working day (Algemene termijnenwet).</li>
<li>By post, your objection is on time if you send it before the end of the period and it arrives within a week after that (article 6:9 Awb).</li>
</ol>
<p><b>Note:</b> some decisions have a shorter period, such as some asylum decisions. Always check the period at the bottom of your letter and choose it in the calculator.</p>
<p><b>See also:</b> <a href="/en/calculators/netto-salaris.html">Net salary calculator</a> · <a href="/nl/articles/legal-aid-lawyer-toevoeging.html">Legal aid (Dutch)</a></p>
</section>
''',
        faq=[
            ('When does the objection period start?', 'On the day after the decision is made known, usually the date on the letter, not the day you received it.'),
            ('What if the last day is a public holiday?', 'If it falls on a Saturday, Sunday or public holiday, the period runs until the next working day. The calculator does this for you.'),
            ('I missed the deadline. What now?', 'File as soon as possible and explain why you are late. The authority decides whether the delay is excusable (verschoonbaar); if not, the objection is not considered.'),
            ('Can I object without all my reasons?', 'Yes, with a short pro forma objection before the deadline, asking for extra time to send your reasons.'),
        ],
        ai='Reviewed by the publisher Ahmad Alzoubi. The rules come from the law text on wetten.overheid.nl (see sources). The period stated in your own letter is what counts.',
    ),
}
