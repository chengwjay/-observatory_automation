from datetime import date, timedelta
import datetime
import calendar


def get_next_nine_days_date():
    
    today = date.today()
    result = {}
    for offset_days in range(1, 10):  # next 9 days excluding today
        target_date = today + timedelta(days=offset_days)
        month_abbr = calendar.month_abbr[target_date.month]
        day_abbr = calendar.day_abbr[target_date.weekday()]
        key = f"{target_date.day} {month_abbr}"
        result[key] = '(' + day_abbr + ')'
    return result


def get_the_day_after_tomorrow():
    # 获取当前日期
    today = datetime.datetime.now()
    # 返回0-6，周一是0，周日是6
    weekday_num = today.weekday()
    the_day_after_tomorrow_num = weekday_num + 2
    if the_day_after_tomorrow_num <= 6:
        return the_day_after_tomorrow_num
    else:
        return the_day_after_tomorrow_num - 7

if __name__ == '__main__':
    print(get_the_day_after_tomorrow())