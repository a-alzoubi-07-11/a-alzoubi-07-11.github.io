# قائمة تعميق الأدلة (أسئلة شائعة + أمثلة)

الهدف لكل دليل، بالعربي والهولندي معاً:
- 10 أسئلة شائعة على الأقل، أجوبتها عملية ومحددة.
- قسم «أمثلة توضيحية» (أمثلة توضيحية وليست حالات أشخاص حقيقيين / Illustratief, geen echte personen) فيه حساب أو سيناريو خطوة بخطوة.
- أعد قراءة المصادر الرسمية قبل أي رقم جديد، وحدّث src_note بتاريخ القراءة، وlastmod في sitemap.xml.
- الطريقة: أضف للنهاية ملف الوحدة كتلة `#deepen-YYYY-MM-DD` تضيف إلى AR/NL body وfaq (انظر a_kinderbijslag.py)، ثم `python3 tools/articles/run_batch.py a_x`. لوحدات content_2026_11_* استعمل publish_new_guides بنفس التاريخ الأصلي.
- أضف أيضاً «حالات خاصة» (قاعدة 3ب في CLAUDE.md): 3 حالات على الأقل في `tools/articles/cases/<slug>.txt`، كل حالة من صفحة رسمية قرأتها الآن، ثم `python3 tools/guide_cases.py` و`python3 tools/check_numbers.py`.
- إذا رفض `run_batch.py` أو `en_build.py` البناء (refused: … would lose sections) فالصفحة أحدث من الوحدة: عدّل ملفات HTML الثلاثة مباشرة ولا تتجاوز الرفض.
- ضع [x] عند الانتهاء مع التاريخ.

## تم

- [x] housing-rent-allowance-2026 (2026-11-25)
- [x] kinderbijslag-guide (2026-11-25)
- [x] kindgebonden-budget-guide (2026-11-25)
- [x] student-finance (2026-11-25)

## الدور (الأضعف أولاً): أسئلة حالية | أمثلة حالية | الملف

- [x] bol-bbl-comparison (2026-12-12)
- [x] dutch-school-system-basisschool (2026-12-12)
- [x] essential-apps-netherlands (2026-12-13)
- [x] family-reunification-mvv-ind (2026-12-13)
- [x] health-insurance-newcomers (2026-12-02)
- [x] huisarts-registration (2026-12-14)
- [x] ing-bank-app-card-guide (2026-12-14)
- [x] internet-phone-contract-cancel (2026-12-15)
- [x] mbo-conditions (2026-12-15)
- [x] mbo-dutch-language-options (2026-12-16)
- [x] mbo-hbo-wo-comparison (2026-12-16)
- [x] minimum-wage-netherlands (2026-12-17)
- [x] ns-train-ov-chipkaart-ovpay (2026-12-17)
- [x] toeslagpartner-guide (2026-12-18)
- [x] wmo-home-support (2026-12-18)
- [x] permanent-residence-regular-route (2026-12-19)
- [x] zorgtoeslag-guide (2026-12-19)
- [x] single-parent-support (2026-12-20)
- [x] annual-tax-return-2026 (2026-12-20)
- [x] asylum-family-reunification (2026-12-21)
- [x] bsn-municipality-registration (2026-12-21)
- [x] cbr-driving-license-netherlands (2026-12-22)
- [x] debt-help-schuldhulp (2026-12-21)
- [x] digid-registration-guide | FAQ 6 | examples 0 | (no module: edit the HTML of both languages directly)
- [x] employment-contracts-labor-law-2026 | FAQ 6 | examples 0 | tools/articles/modules/a_contracts.py
- [x] energy-contracts-saving-2026 | FAQ 6 | examples 0 | tools/articles/modules/a_energy.py | done 2026-12-24
- [x] health-insurance-2027 | FAQ 6 | examples 0 | tools/articles/modules/a_health27.py | done 2026-12-24
- [x] inburgering-integration-law-2026 | FAQ 6 | examples 0 | tools/articles/modules/a_inburgering.py | done 2026-12-25
- [x] kvk-zzp-business-netherlands | FAQ 6 | examples 0 | tools/articles/modules/a_kvk.py | done 2026-12-25
- [x] municipal-taxes-exemption-kwijtschelding | FAQ 6 | examples 0 | tools/articles/modules/a_kwijt.py | done 2026-12-28
- [x] nt2-b1-exam-guide (2026-12-21)
- [x] prinsjesdag-2026-changes | FAQ 6 | examples 0 | tools/articles/modules/a_prinsjesdag.py | done 2026-12-22 (freshness run, FAQ 16)
- [x] social-assistance-bijstand | FAQ 6 | examples 0 | tools/articles/modules/a_bijstand.py | done 2026-12-28
- [x] temporary-agency-work-rights | FAQ 6 | examples 0 | tools/articles/modules/a_uitzend.py | done 2026-12-30
- [x] toeslagen-income-update | FAQ 6 | examples 0 | tools/articles/modules/a_toeslag_income.py | done 2026-12-30
- [x] unemployment-benefit-ww (2026-12-21)
- [x] zero-hours-contract | FAQ 6 | examples 0 | tools/articles/modules/a_zero_hours.py | done 2027-01-01
- [ ] permanent-residence-asylum-route | FAQ 6 | examples 1 | tools/articles/modules/a_permres_asiel.py
- [ ] dutch-payslip-explained | FAQ 6 | examples 2 | tools/articles/modules/a_payslip.py
- [ ] birth-parental-leave | FAQ 6 | examples 6 | tools/articles/modules/a_leave.py
- [ ] energy-emergency-fund-2027 | FAQ 6 | examples 6 | tools/articles/modules/a_noodfonds.py
- [ ] eu-permanent-residence-netherlands | FAQ 7 | examples 0 | tools/articles/modules/a_permres.py
- [ ] dutch-naturalisation-guide | FAQ 8 | examples 0 | tools/articles/modules/a_natural.py
- [ ] social-housing-sociale-huurwoning | FAQ 8 | examples 2 | tools/articles/modules/a_social.py
- [ ] tenant-rights-netherlands | FAQ 8 | examples 4 | tools/articles/modules/a_tenant.py
- [ ] asylum-residence-hub | FAQ 9 | examples 0 | tools/articles/modules/a_asylumhub.py
- [ ] traffic-fines-cjib | FAQ 9 | examples 7 | tools/articles/modules/a_cjib.py
- [ ] trending-jobs-2026 | FAQ 10 | examples 1 | tools/articles/modules/a_jobs.py
- [ ] foreign-driving-license-exchange | FAQ 10 | examples 4 | tools/articles/modules/a_license_exchange.py
- [ ] hbo-wo-university-newcomers | FAQ 10 | examples 4 | tools/articles/modules/a_hbo_wo_newcomers.py
- [ ] special-assistance-bijzondere-bijstand | FAQ 10 | examples 4 | tools/articles/modules/a_bijzonder.py
- [ ] year-end-checklist-2026 | FAQ 10 | examples 4 | tools/articles/modules/a_yearend.py
- [ ] syrian-documents-legalisation-translation | FAQ 10 | examples 6 | tools/articles/modules/a_syrdocs.py
- [ ] sick-pay-ziektewet-wia | FAQ 10 | examples 8 | tools/articles/modules/a_ziek.py
- [ ] aow-aio-pension | FAQ 11 | examples 1 | tools/articles/modules/a_aow.py
- [ ] change-address-netherlands | FAQ 11 | examples 2 | tools/articles/modules/a_address.py
- [ ] liability-home-insurance | FAQ 11 | examples 2 | tools/articles/modules/a_insurance.py
- [ ] diploma-evaluation-sbb | FAQ 11 | examples 4 | tools/articles/modules/a_diploma.py
- [ ] dutch-government-terms-glossary | FAQ 12 | examples 2 | tools/articles/modules/a_glossary.py
- [ ] childcare-allowance-kinderopvangtoeslag | FAQ 12 | examples 4 | tools/articles/modules/a_kinderopvang.py
- [ ] asylum-two-status-system-2026 | FAQ 12 | examples 6 | tools/articles/modules/a_twostatus.py
- [ ] scams-phishing-netherlands | FAQ 13 | examples 1 | tools/articles/modules/a_scams.py
- [ ] bezwaar-objection-letter | FAQ 13 | examples 4 | tools/articles/modules/a_bezwaar.py
- [ ] legal-aid-lawyer-toevoeging | FAQ 13 | examples 4 | tools/articles/modules/a_legalaid.py
- [ ] pregnancy-newborn-care | FAQ 13 | examples 4 | tools/articles/modules/a_pregnancy.py
- [ ] adult-learning-finance | FAQ 13 | examples 6 | tools/articles/modules/a_learn.py
- [ ] diploma-recognition-by-education-level | FAQ 16 | examples 4 | tools/articles/modules/a_diplomalevels.py

## مقالات بلا «حالات خاصة» بعد (تُضاف واحدة أو أكثر كل يوم)

- [ ] bol-bbl-comparison
- [ ] changes-1-january-2027
- [ ] diploma-evaluation-sbb
- [ ] dutch-government-terms-glossary
- [ ] dutch-websites-social-media-guide
- [ ] enschede-twente-guide
- [ ] essential-apps-netherlands
- [ ] eu-permanent-residence-netherlands
- [ ] ind-income-requirement-bruto-netto
- [ ] insurance-overview
- [ ] liability-home-insurance
- [ ] mbo-dutch-language-options
- [ ] ns-train-ov-chipkaart-ovpay
- [ ] nt2-b1-exam-guide
- [ ] permanent-residence-asylum-route
- [ ] prinsjesdag-2026-changes
- [ ] single-parent-support
- [ ] study-in-netherlands-universities-costs-international
- [ ] toeslagen-income-update
- [ ] toeslagpartner-guide
- [ ] trending-jobs-2026
- [ ] uaf-study-work-programmes-refugees
- [ ] year-end-checklist-2026
