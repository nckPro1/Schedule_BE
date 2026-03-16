import unicodedata
import re


def remove_accent(text: str) -> str:
    text = unicodedata.normalize('NFD', text)
    text = ''.join(c for c in text if unicodedata.category(c) != 'Mn')
    return text.lower()


def sinh_ma(ho_ten: str, existing_codes: list[str]) -> str:
    """
    Công thức: tên + chữ cái đầu họ + chữ cái đầu từng tên đệm (bỏ dấu, lowercase)

    Ví dụ:
      Lê Văn Nam            → namlv
      Nguyễn Văn Nam        → namnv
      Nguyễn Trần Văn Hoàng → hoangntv   (họ kép)
      Lê Anh                → anhl       (không có tên đệm)
    """
    parts = ho_ten.strip().split()
    if not parts:
        return ""

    ten = remove_accent(parts[-1])
    initials = "".join(remove_accent(p)[0] for p in parts[:-1])
    base_code = re.sub(r'[^a-z0-9]', '', ten + initials)

    if base_code not in existing_codes:
        return base_code

    i = 1
    while f"{base_code}{i:02d}" in existing_codes:
        i += 1
    return f"{base_code}{i:02d}"
