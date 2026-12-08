"""مولّد تلقائياً — مكتبة pshield لـ APL.

مكتبة pshield للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pshield، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PSHIELD_FUNCS = {
    "بشيلد_بشيلد_برومبت_شيلد": "pshield.pshield.PromptShield",
    "بشيلد_بشيلد_برومبت_شيلد_بروتيكت": "pshield.pshield.PromptShield.protect",
    "بشيلد_بشيلد_برومبت_شيلد_جلب_مابينج": "pshield.pshield.PromptShield.get_mapping",
    "بشيلد_بشيلد_برومبت_شيلد_ريستور": "pshield.pshield.PromptShield.restore",
    "بشيلد_بشيلد_برومبت_شيلد_ريستور_كل": "pshield.pshield.PromptShield.restore_all",
    "بشيلد_تيست_بشيلد_تيست_اسم_ريبلاسيمينت": "pshield.test_pshield.test_name_replacement",
    "بشيلد_تيست_بشيلد_تيست_النوم_كود_نورماليزاتيون": "pshield.test_pshield.test_alnum_code_normalization",
    "بشيلد_تيست_بشيلد_تيست_اماونت_ريبلاسيمينت": "pshield.test_pshield.test_amount_replacement",
    "بشيلد_تيست_بشيلد_تيست_بتك_ادريس_ريبلاسيمينت": "pshield.test_pshield.test_btc_address_replacement",
    "بشيلد_تيست_بشيلد_تيست_بلاك_ريبلاسيمينت": "pshield.test_pshield.test_place_replacement",
    "بشيلد_تيست_بشيلد_تيست_بلاك_كاونتري": "pshield.test_pshield.test_place_country",
    "بشيلد_تيست_بشيلد_تيست_تاريخ_ريبلاسيمينت": "pshield.test_pshield.test_date_replacement",
    "بشيلد_تيست_بشيلد_تيست_ترجمة_إلى_فرينتش": "pshield.test_pshield.test_translation_to_french",
    "بشيلد_تيست_بشيلد_تيست_ترجمة_ويث_مولتيبل_لانجواجيس": "pshield.test_pshield.test_translation_with_multiple_languages",
    "بشيلد_تيست_بشيلد_تيست_جوت_ريبلاسيمينت": "pshield.test_pshield.test_jwt_replacement",
    "بشيلد_تيست_بشيلد_تيست_ريبيتيد_ينتيتي_سام_بلاسيهولدير": "pshield.test_pshield.test_repeated_entity_same_placeholder",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_اماونتس_انونيميزيد": "pshield.test_pshield.test_sample_input_amounts_anonymized",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_جوت_فولي_انونيميزيد": "pshield.test_pshield.test_sample_input_jwt_fully_anonymized",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_داتيس_انونيميزيد": "pshield.test_pshield.test_sample_input_dates_anonymized",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_ديتيرمينيستيك_نومبيرينج": "pshield.test_pshield.test_sample_input_deterministic_numbering",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_فونيس_انونيميزيد": "pshield.test_pshield.test_sample_input_phones_anonymized",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_كاردس_انونيميزيد": "pshield.test_pshield.test_sample_input_cards_anonymized",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_كريبتو_ادريسيس_انونيميزيد": "pshield.test_pshield.test_sample_input_crypto_addresses_anonymized",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_كوديس_انونيميزيد": "pshield.test_pshield.test_sample_input_codes_anonymized",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_كورديناتيس_انونيميزيد": "pshield.test_pshield.test_sample_input_coordinates_anonymized",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_ميموري_انونيميزيد": "pshield.test_pshield.test_sample_input_memory_anonymized",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_ورلس_انونيميزيد": "pshield.test_pshield.test_sample_input_urls_anonymized",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_وسيرناميس_انونيميزيد": "pshield.test_pshield.test_sample_input_usernames_anonymized",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_يبس_انونيميزيد": "pshield.test_pshield.test_sample_input_ips_anonymized",
    "بشيلد_تيست_بشيلد_تيست_عينة_ينبوت_يميلس_انونيميزيد": "pshield.test_pshield.test_sample_input_emails_anonymized",
    "بشيلد_تيست_بشيلد_تيست_فون_ريبلاسيمينت": "pshield.test_pshield.test_phone_replacement",
    "بشيلد_تيست_بشيلد_تيست_كريديت_كارد_ريبلاسيمينت": "pshield.test_pshield.test_credit_card_replacement",
    "بشيلد_تيست_بشيلد_تيست_كف_ريبلاسيمينت": "pshield.test_pshield.test_cvv_replacement",
    "بشيلد_تيست_بشيلد_تيست_كورديناتيس_ريبلاسيمينت": "pshield.test_pshield.test_coordinates_replacement",
    "بشيلد_تيست_بشيلد_تيست_مولتيبل_ينتيتيس": "pshield.test_pshield.test_multiple_entities",
    "بشيلد_تيست_بشيلد_تيست_ميموري_ريبلاسيمينت": "pshield.test_pshield.test_memory_replacement",
    "بشيلد_تيست_بشيلد_تيست_نو_ترجمة_فور_ينجليش": "pshield.test_pshield.test_no_translation_for_english",
    "بشيلد_تيست_بشيلد_تيست_نو_سينسيتيف_بيانات": "pshield.test_pshield.test_no_sensitive_data",
    "بشيلد_تيست_بشيلد_تيست_ورل_ريبلاسيمينت": "pshield.test_pshield.test_url_replacement",
    "بشيلد_تيست_بشيلد_تيست_وسيرنام_ريبلاسيمينت": "pshield.test_pshield.test_username_replacement",
    "بشيلد_تيست_بشيلد_تيست_وفيرلابينج_ينتيتيس": "pshield.test_pshield.test_overlapping_entities",
    "بشيلد_تيست_بشيلد_تيست_يب_ريبلاسيمينت": "pshield.test_pshield.test_ip_replacement",
    "بشيلد_تيست_بشيلد_تيست_يث_ادريس_ريبلاسيمينت": "pshield.test_pshield.test_eth_address_replacement",
    "بشيلد_تيست_بشيلد_تيست_يكسبيري_ريبلاسيمينت": "pshield.test_pshield.test_expiry_replacement",
    "بشيلد_تيست_بشيلد_تيست_يمبتي_نص": "pshield.test_pshield.test_empty_string",
    "بشيلد_تيست_بشيلد_تيست_يميل_ريبلاسيمينت": "pshield.test_pshield.test_email_replacement",
}

PSHIELD_CONSTS = {
    "بشيلد_تيست_بشيلد_عينة_INPUT": "pshield.test_pshield.SAMPLE_INPUT",
}

IMPORT_MODULES = ['pshield', 'pshield.pshield', 'pshield.test_pshield']
IMPORT_CHECK = r"(?<![\w.])(?:pshield)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PSHIELD_HELP = [
    "# pshield - مكتبة pshield للغة APL",
]

_PSHIELD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pshield_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PSHIELD_CONSTS:
        return PSHIELD_CONSTS[word]
    if word in PSHIELD_FUNCS:
        return PSHIELD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PSHIELD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PSHIELD_TOKEN.sub(_pshield_replace, text)
