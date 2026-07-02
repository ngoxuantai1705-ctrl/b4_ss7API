# Phân tích Input
# API: GET /orders/{order_id}/payment
# Nhận vào:
# - order_id (int): ID của đơn hàng cần tra cứu.

# Output thành công
# - HTTP 200 OK
# - Trả về payment_status và method của đơn hàng.

# Output thất bại
# - HTTP 404 nếu không tìm thấy đơn hàng.
# - HTTP 500 nếu xảy ra lỗi hệ thống.

# Giải pháp 1: Dùng List
# - Lưu dữ liệu trong List.
# - Duyệt từng phần tử để tìm order_id.
# - Nếu tìm thấy thì trả về thông tin.
# - Nếu không tìm thấy thì trả về 404.

# Giải pháp 2: Dùng Dict
# - Lưu dữ liệu trong Dict.
# - Dùng order_id làm key để tra cứu trực tiếp.
# - Nếu tìm thấy thì trả về thông tin.
# - Nếu không tìm thấy thì trả về 404.
# - Cách này nhanh hơn List khi dữ liệu lớn.

from fastapi import FastAPI, HTTPException

app = FastAPI()

orders_dict = {
    1: {
        "id": 1,
        "code": "SP001",
        "payment_status": "PAID",
        "method": "BANK_TRANSFER"
    },
    2: {
        "id": 2,
        "code": "SP002",
        "payment_status": "UNPAID",
        "method": "NONE"
    }
}

@app.get("/orders/{order_id}/payment")
def get_payment(order_id: int):
    try:
        order = orders_dict.get(order_id)

        if order is None:
            raise HTTPException(status_code=404, detail="Đơn hàng không tồn tại")

        return {
            "payment_status": order["payment_status"],
            "method": order["method"]
        }

    except HTTPException:
        raise
    except:
        raise HTTPException(status_code=500, detail="Đã xảy ra lỗi hệ thống")
