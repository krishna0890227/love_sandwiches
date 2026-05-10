import gspread
from google.oauth2.service_account import Credentials

scope = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive.file",
    "https://www.googleapis.com/auth/drive"
    ]

# # CREDS = Credentials.from_service_account_file('cres.json')
# # SCOPED_CREDS = CREDS.with_scopes(SCOPE)
# # GSPREAD_CLIENT = gspread.authorize(SCOPED_CREDS)
# SHEET = GSPREAD_CLIENT.open('love_sandwiches')

# sales =SHEET.worksheet('sales')

# data = sales.get_all_values()
# print(data)

# ====================
# scope = [
#     "https://www.googleapis.com/auth/spreadsheets",
#     "https://www.googleapis.com/auth/drive"
# ]

creds = Credentials.from_service_account_file(
    "cres.json",
    scopes=scope
)

client = gspread.authorize(creds)

sheet = client.open("Love_sandwiches").sheet1
# sheet = client.open_by_key(
#     "1ZJ1imtd16FJMiQkwb1AJS5bt0fN9uwkXgYkuwwAbgF8"
# ).sheet1

data = sheet.get_all_records()
print(data)
  