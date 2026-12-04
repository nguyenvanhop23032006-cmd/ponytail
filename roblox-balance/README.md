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

## "Limit send mỗi tháng" và gói Roblox Plus

Từ 30/4/2026, người có gói **Roblox Plus** được gửi Robux cho người khác, có hạn mức. Theo [thông báo của Roblox ngày 20/5/2026](https://devforum.roblox.com/t/update-on-roblox-plus-transfers-and-community-gifting/4637912), hạn mức là:

| Tài khoản | Mỗi ngày | Mỗi tháng |
|---|---|---|
| Mặc định | 500 | 1.000 |
| Bật xác minh 2 bước, tài khoản không vi phạm | 5.000 | 10.000 |

Roblox có thể đổi các con số này bất cứ lúc nào.

Script **không** in ra hạn mức còn lại và **không** in ngày hết hạn gói Plus, vì Roblox chưa có API công khai nào trả về hai thông tin này (đã kiểm tra tài liệu ngày 4/12/2026). Chính trang web Roblox hiện cũng chỉ báo lỗi khi bạn đã chạm hạn mức. Script chỉ in tổng Robux vào/ra trong tháng mà Roblox tự báo, nên bạn tự trừ ra được phần đã gửi.

## Bảo mật cookie

- Cookie `.ROBLOSECURITY` = toàn quyền tài khoản. Ai có nó là vào được tài khoản của bạn.
- Chỉ để trong biến môi trường trên máy bạn. Đừng commit, đừng dán vào chat, đừng gửi cho ai.
- Script không in, không lưu cookie. Đăng xuất trên roblox.com sẽ vô hiệu cookie cũ.
- Roblox không có Open Cloud API key cho số dư Robux cá nhân, nên đây là cách duy nhất hiện có.
