# roblox-balance

Xem **số dư Robux** và **tổng Robux trong tháng này** của chính tài khoản bạn. Chỉ đọc: không gửi, không chi, không chuyển Robux.

```bash
export ROBLOSECURITY='dán cookie .ROBLOSECURITY của bạn'   # Windows PowerShell: $env:ROBLOSECURITY='...'
python3 check_robux.py
```

Cần Python 3, không cần cài thêm gì.

## Lấy dữ liệu từ đâu

- Số dư: `GET https://economy.roblox.com/v1/user/currency` (API legacy của Roblox, chỉ cho chính người đăng nhập).
- Tháng này: `GET https://economy.roblox.com/v2/users/{id}/transaction-totals?timeFrame=Month&transactionType=summary`, cùng số liệu trang Transactions trên roblox.com. Script in nguyên các trường Roblox trả về.

## "Limit send mỗi tháng"

Roblox **không có** chức năng gửi Robux giữa người với người, nên cũng **không có** API nào trả về "hạn mức gửi mỗi tháng". Script không bịa con số này; nó chỉ in tổng Robux vào/ra trong tháng mà Roblox tự báo.

## Bảo mật cookie

- Cookie `.ROBLOSECURITY` = toàn quyền tài khoản. Ai có nó là vào được tài khoản của bạn.
- Chỉ để trong biến môi trường trên máy bạn. Đừng commit, đừng dán vào chat, đừng gửi cho ai.
- Script không in, không lưu cookie. Đăng xuất trên roblox.com sẽ vô hiệu cookie cũ.
- Roblox không có Open Cloud API key cho số dư Robux cá nhân, nên đây là cách duy nhất hiện có.
