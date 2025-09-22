import gradio as gr

# --- 1. BỘ NÃO KEYWORD (Giữ nguyên như cũ) ---
KEYWORD_DATA = {
    'size_consulting': {
        'category': 'Sản phẩm & Tư vấn',
        'primary_question': 'Tư vấn chọn size',
        'keywords': [('tư vấn', 'size'), ('chọn', 'size'), 'bảng size'],
        'answer': "Để chọn size chuẩn nhất, bạn có thể **cung cấp chiều cao và cân nặng** để shop tư vấn trực tiếp. Ngoài ra, bạn có thể tham khảo bảng size chi tiết trong phần mô tả của mỗi sản phẩm nhé."
    },
    'material_care': {
        'category': 'Sản phẩm & Tư vấn',
        'primary_question': 'Cách bảo quản sản phẩm',
        'keywords': ['bảo quản', ('giặt', 'đồ'), ('chất liệu', 'vải')],
        'answer': "Để sản phẩm bền đẹp, bạn lưu ý:\n- **Đối với Lụa/Voan:** Nên giặt tay nhẹ nhàng, không vắt mạnh và phơi trong bóng râm.\n- **Đối với Len:** Giặt khô hoặc giặt tay với nước lạnh, phơi phẳng trên mặt sàn."
    },
    'policy_return': {
        'category': 'Chính sách & Hỗ trợ',
        'primary_question': 'Chính sách đổi trả',
        'keywords': ['đổi trả', 'hoàn hàng', ('hàng', 'lỗi'), ('không', 'vừa')],
        'answer': "Chào bạn, shop có chính sách đổi trả linh hoạt trong vòng **7 ngày** kể từ ngày nhận hàng với điều kiện sản phẩm còn nguyên tem, mác và chưa qua sử dụng. Bạn chỉ cần liên hệ hotline để được hỗ trợ ạ."
    },
    'payment_methods': {
        'category': 'Chính sách & Hỗ trợ',
        'primary_question': 'Phương thức thanh toán',
        'keywords': ['thanh toán', 'trả góp', 'quẹt thẻ', 'cod'],
        'answer': "Shop hỗ trợ đa dạng hình thức thanh toán ạ:\n1. **Thanh toán khi nhận hàng (COD)**.\n2. **Chuyển khoản ngân hàng**.\n3. **Ví điện tử (MoMo, ZaloPay)**.\n4. **Quẹt thẻ** trực tiếp tại cửa hàng."
    },
    'shipping_fee': {
        'category': 'Vận chuyển & Đơn hàng',
        'primary_question': 'Phí vận chuyển',
        'keywords': ['phí ship', 'phí vận chuyển', 'ship bao nhiêu', 'freeship', ('miễn phí', 'vận chuyển')],
        'answer': "Dạ, phí ship nội thành là 20,000đ, ngoại thành từ 30,000đ. Đặc biệt, shop **Freeship toàn quốc** cho đơn hàng từ **500,000đ** trở lên ạ!"
    },
    'shipping_time': {
        'category': 'Vận chuyển & Đơn hàng',
        'primary_question': 'Thời gian giao hàng',
        'keywords': [('bao lâu', 'nhận hàng'), ('mấy ngày', 'có hàng'), 'thời gian giao', ('ship', 'nhanh không')],
        'answer': "Thời gian giao hàng dự kiến là từ **2-5 ngày** làm việc, không tính cuối tuần và các ngày lễ bạn nhé."
    },
    'order_tracking': {
        'category': 'Vận chuyển & Đơn hàng',
        'primary_question': 'Theo dõi đơn hàng',
        'keywords': [('theo dõi', 'đơn hàng'), ('kiểm tra', 'đơn hàng'), ('tình trạng', 'đơn')],
        'answer': "Sau khi đặt hàng, shop sẽ gửi bạn một **mã vận đơn**. Bạn có thể dùng mã này để tra cứu hành trình đơn hàng trên website của đơn vị vận chuyển nhé."
    }
}


# --- 2. CÁC HÀM LOGIC (Giữ nguyên như cũ) ---
def find_answer_by_keywords(user_input):
    user_input = user_input.lower()
    sorted_intents = sorted(
        KEYWORD_DATA.items(),
        key=lambda item: max(len(k) if isinstance(k, tuple) else 1 for k in item[1]['keywords']),
        reverse=True
    )
    for intent_key, data in sorted_intents:
        for keyword_rule in data['keywords']:
            if isinstance(keyword_rule, tuple):
                if all(k in user_input for k in keyword_rule):
                    return data['answer']
            else:
                if keyword_rule in user_input:
                    return data['answer']
    return None


def handle_user_query(user_input, history):
    history.append({'role': 'user', 'content': user_input})
    answer = find_answer_by_keywords(user_input)
    if answer:
        history.append({'role': 'assistant', 'content': answer})
    else:
        default_answer = "Xin lỗi, tôi chưa hiểu rõ câu hỏi của bạn. Bạn có thể chọn một trong các chủ đề có sẵn bên dưới."
        history.append({'role': 'assistant', 'content': default_answer})
    return history, ""


def handle_menu_click(primary_question, history):
    for data in KEYWORD_DATA.values():
        if data['primary_question'] == primary_question:
            answer = data['answer']
            history.append({'role': 'user', 'content': primary_question})
            history.append({'role': 'assistant', 'content': answer})
            break
    return history


# --- 3. GIAO DIỆN ĐÃ SỬA LẠI PHẦN HIỂN THỊ ẢNH ---
with gr.Blocks(theme=gr.themes.Soft(primary_hue="emerald", secondary_hue="green"),
               css="footer {visibility: hidden}") as demo:
    # --- PHẦN HEADER ĐÃ SỬA ---
    with gr.Row():
        # # Cột cho ảnh
        with gr.Column(scale=1, min_width=100):
            # Dòng code đúng, không có tham số 'display'
            gr.Image('meo.jpg', show_label=False, interactive=False, height=100, width=100)

        # Cột cho chữ
        with gr.Column(scale=4):
            gr.Markdown(
                """
                <div style="text-align: left; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; display: block; margin-left: -10px;">
                    <h1 style="color: #00695c; text-align: center;">Trợ lý Thời trang</h1>
                    <p style="color: #555; text-align: center;">Hỏi bất cứ điều gì, tôi sẽ nhận diện từ khóa để trả lời!</p>
                </div>
                """
            )

    chatbot = gr.Chatbot(type='messages', height=400)

    with gr.Accordion("👇 Menu các chủ đề thường gặp", open=True):
        categories = sorted(list(set(d['category'] for d in KEYWORD_DATA.values())))
        with gr.Tabs():
            for category in categories:
                with gr.TabItem(category):
                    with gr.Column():
                        for data in KEYWORD_DATA.values():
                            if data['category'] == category:
                                btn = gr.Button(data['primary_question'])
                                btn.click(handle_menu_click, inputs=[btn, chatbot], outputs=chatbot)

    textbox = gr.Textbox(placeholder="Ví dụ: shop ơi tư vấn size cho mình với...", show_label=False)
    textbox.submit(handle_user_query, inputs=[textbox, chatbot], outputs=[chatbot, textbox])

if __name__ == "__main__":
    demo.launch()