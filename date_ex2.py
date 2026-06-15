from datetime import datetime

def parse_and_inspect_date(date_str):
    """Kiểm tra tính hợp lệ của chuỗi ngày tháng."""
    try:
        valid_date = datetime.strptime(date_str, "%Y-%m-%d")
        return True, valid_date
    except ValueError:
        return False, None