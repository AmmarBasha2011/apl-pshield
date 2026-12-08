# مكتبة pshield للغة APL

مكتبة pshield للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pshield`.

## التثبيت

```
عمار مكتبة تحميل pshield
```

أو من داخل مشروعك:

```apl
استورد pshield
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pshield`، فلازم تكون متسطبة:

```
pip install pshield
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 46، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بشيلد_بشيلد_برومبت_شيلد` | `pshield.pshield.PromptShield` | دالة |
| `بشيلد_بشيلد_برومبت_شيلد_بروتيكت` | `pshield.pshield.PromptShield.protect` | دالة |
| `بشيلد_بشيلد_برومبت_شيلد_جلب_مابينج` | `pshield.pshield.PromptShield.get_mapping` | دالة |
| `بشيلد_بشيلد_برومبت_شيلد_ريستور` | `pshield.pshield.PromptShield.restore` | دالة |
| `بشيلد_بشيلد_برومبت_شيلد_ريستور_كل` | `pshield.pshield.PromptShield.restore_all` | دالة |
| `بشيلد_تيست_بشيلد_تيست_اسم_ريبلاسيمينت` | `pshield.test_pshield.test_name_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_النوم_كود_نورماليزاتيون` | `pshield.test_pshield.test_alnum_code_normalization` | دالة |
| `بشيلد_تيست_بشيلد_تيست_اماونت_ريبلاسيمينت` | `pshield.test_pshield.test_amount_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_بتك_ادريس_ريبلاسيمينت` | `pshield.test_pshield.test_btc_address_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_بلاك_ريبلاسيمينت` | `pshield.test_pshield.test_place_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_بلاك_كاونتري` | `pshield.test_pshield.test_place_country` | دالة |
| `بشيلد_تيست_بشيلد_تيست_تاريخ_ريبلاسيمينت` | `pshield.test_pshield.test_date_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_ترجمة_إلى_فرينتش` | `pshield.test_pshield.test_translation_to_french` | دالة |
| `بشيلد_تيست_بشيلد_تيست_ترجمة_ويث_مولتيبل_لانجواجيس` | `pshield.test_pshield.test_translation_with_multiple_languages` | دالة |
| `بشيلد_تيست_بشيلد_تيست_جوت_ريبلاسيمينت` | `pshield.test_pshield.test_jwt_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_ريبيتيد_ينتيتي_سام_بلاسيهولدير` | `pshield.test_pshield.test_repeated_entity_same_placeholder` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_اماونتس_انونيميزيد` | `pshield.test_pshield.test_sample_input_amounts_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_جوت_فولي_انونيميزيد` | `pshield.test_pshield.test_sample_input_jwt_fully_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_داتيس_انونيميزيد` | `pshield.test_pshield.test_sample_input_dates_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_ديتيرمينيستيك_نومبيرينج` | `pshield.test_pshield.test_sample_input_deterministic_numbering` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_فونيس_انونيميزيد` | `pshield.test_pshield.test_sample_input_phones_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_كاردس_انونيميزيد` | `pshield.test_pshield.test_sample_input_cards_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_كريبتو_ادريسيس_انونيميزيد` | `pshield.test_pshield.test_sample_input_crypto_addresses_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_كوديس_انونيميزيد` | `pshield.test_pshield.test_sample_input_codes_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_كورديناتيس_انونيميزيد` | `pshield.test_pshield.test_sample_input_coordinates_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_ميموري_انونيميزيد` | `pshield.test_pshield.test_sample_input_memory_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_ورلس_انونيميزيد` | `pshield.test_pshield.test_sample_input_urls_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_وسيرناميس_انونيميزيد` | `pshield.test_pshield.test_sample_input_usernames_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_يبس_انونيميزيد` | `pshield.test_pshield.test_sample_input_ips_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_يميلس_انونيميزيد` | `pshield.test_pshield.test_sample_input_emails_anonymized` | دالة |
| `بشيلد_تيست_بشيلد_تيست_فون_ريبلاسيمينت` | `pshield.test_pshield.test_phone_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_كريديت_كارد_ريبلاسيمينت` | `pshield.test_pshield.test_credit_card_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_كف_ريبلاسيمينت` | `pshield.test_pshield.test_cvv_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_كورديناتيس_ريبلاسيمينت` | `pshield.test_pshield.test_coordinates_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_مولتيبل_ينتيتيس` | `pshield.test_pshield.test_multiple_entities` | دالة |
| `بشيلد_تيست_بشيلد_تيست_ميموري_ريبلاسيمينت` | `pshield.test_pshield.test_memory_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_نو_ترجمة_فور_ينجليش` | `pshield.test_pshield.test_no_translation_for_english` | دالة |
| `بشيلد_تيست_بشيلد_تيست_نو_سينسيتيف_بيانات` | `pshield.test_pshield.test_no_sensitive_data` | دالة |
| `بشيلد_تيست_بشيلد_تيست_ورل_ريبلاسيمينت` | `pshield.test_pshield.test_url_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_وسيرنام_ريبلاسيمينت` | `pshield.test_pshield.test_username_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_وفيرلابينج_ينتيتيس` | `pshield.test_pshield.test_overlapping_entities` | دالة |
| `بشيلد_تيست_بشيلد_تيست_يب_ريبلاسيمينت` | `pshield.test_pshield.test_ip_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_يث_ادريس_ريبلاسيمينت` | `pshield.test_pshield.test_eth_address_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_يكسبيري_ريبلاسيمينت` | `pshield.test_pshield.test_expiry_replacement` | دالة |
| `بشيلد_تيست_بشيلد_تيست_يمبتي_نص` | `pshield.test_pshield.test_empty_string` | دالة |
| `بشيلد_تيست_بشيلد_تيست_يميل_ريبلاسيمينت` | `pshield.test_pshield.test_email_replacement` | دالة |
| `بشيلد_تيست_بشيلد_عينة_INPUT` | `pshield.test_pshield.SAMPLE_INPUT` | ثابت |
