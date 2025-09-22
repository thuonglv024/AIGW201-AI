import tkinter as tk
from tkinter import scrolledtext
import re

# ======================
# Dữ liệu FAQ
# ======================
faq = {
    "1": {
        "name": "Size & Kích thước",
        "questions": {
            "1": ("Bảng size quần áo như thế nào?", "Chúng tôi có bảng size chi tiết trên website. Bạn cũng có thể nhắn chiều cao, cân nặng để được tư vấn."),
            "2": ("Size M có phù hợp với chiều cao 1m65, 55kg không?", "Thông thường size M sẽ phù hợp với bạn. Tuy nhiên, chúng tôi khuyên bạn đo số đo vòng ngực và vòng eo để chắc chắn."),
            "3": ("Có hỗ trợ tư vấn chọn size không?", "Có, bạn có thể nhắn tin hoặc gọi hotline để được tư vấn miễn phí.")
        }
    },
    "2": {
        "name": "Chất liệu",
        "questions": {
            "1": ("Áo này làm bằng chất liệu gì?", "Sản phẩm được làm từ cotton 100%, thoáng mát và thấm hút mồ hôi tốt."),
            "2": ("Vải có co giãn không?", "Có, vải cotton pha spandex giúp co giãn nhẹ, thoải mái khi vận động."),
            "3": ("Có dễ nhăn hoặc phai màu không?", "Vải được xử lý chống nhăn và bền màu khi giặt đúng cách.")
        }
    },
    "3": {
        "name": "Giá cả & Khuyến mãi",
        "questions": {
            "1": ("Sản phẩm này giá bao nhiêu?", "Giá sản phẩm dao động từ 250,000đ - 450,000đ tuỳ mẫu."),
            "2": ("Hiện tại có chương trình khuyến mãi gì không?", "Đang có chương trình giảm giá 20% cho đơn hàng từ 500,000đ."),
            "3": ("Có giảm giá cho học sinh/sinh viên không?", "Hiện tại chưa có chính sách này, nhưng bạn có thể theo dõi fanpage để cập nhật.")
        }
    },
    "4": {
        "name": "Đổi trả & Bảo hành",
        "questions": {
            "1": ("Sản phẩm lỗi có được đổi không?", "Có, bạn có thể đổi sản phẩm lỗi trong vòng 7 ngày."),
            "2": ("Thời gian đổi trả trong bao lâu?", "Bạn có thể đổi trả trong vòng 7 ngày kể từ ngày nhận hàng."),
            "3": ("Có chính sách bảo hành không?", "Một số sản phẩm cao cấp sẽ có bảo hành đường may trong 3 tháng.")
        }
    },
    "5": {
        "name": "Giao hàng & Thanh toán",
        "questions": {
            "1": ("Có giao hàng toàn quốc không?", "Có, chúng tôi giao hàng toàn quốc qua các đơn vị vận chuyển uy tín."),
            "2": ("Thời gian giao hàng bao lâu?", "Từ 2-5 ngày làm việc tùy khu vực."),
            "3": ("Có hỗ trợ thanh toán khi nhận hàng (COD) không?", "Có, bạn có thể thanh toán khi nhận hàng hoặc chuyển khoản.")
        }
    }
}

# (tuỳ chọn) map keyword nhanh nếu bạn muốn ưu tiên trả lời trực tiếp
faq_keywords = {
    "size": "Chúng tôi có bảng size chi tiết, bạn có thể gửi chiều cao cân nặng để được tư vấn.",
    "kích thước": "Bạn có thể xem bảng size trên website hoặc nhắn tin để được hỗ trợ chọn size.",
    "chất liệu": "Sản phẩm được làm từ cotton 100%, thoáng mát và thấm hút mồ hôi.",
    "vải": "Vải cotton pha spandex giúp co giãn thoải mái, ít nhăn.",
    "giá": "Giá sản phẩm dao động từ 250,000đ - 450,000đ tùy mẫu.",
    "khuyến mãi": "Hiện tại có chương trình giảm giá 20% cho đơn hàng từ 500,000đ.",
    "đổi trả": "Bạn có thể đổi trả sản phẩm trong vòng 7 ngày nếu còn nguyên tem mác.",
    "bảo hành": "Một số sản phẩm cao cấp có bảo hành đường may trong 3 tháng.",
    "giao hàng": "Chúng tôi giao hàng toàn quốc qua các đơn vị vận chuyển uy tín.",
    "ship": "Thời gian giao hàng từ 2-5 ngày tùy khu vực.",
    "thanh toán": "Bạn có thể thanh toán khi nhận hàng (COD) hoặc chuyển khoản."
}

# ======================
# Precompute question tokens (index)
# ======================
STOPWORDS = {
    "có","và","là","cho","khi","không","một","những","các","với","được","bạn","tôi",
    "theo","về","này","ấy","đó","đi","ra","ở","thì","đã","rồi","cần"
}

question_index = []  # list of dicts: {section_key, q_key, question, answer, tokens}
_word_pat = re.compile(r'\w+', re.U)

for s_key, section in faq.items():
    for q_key, (ques, ans) in section["questions"].items():
        tokens = [t for t in _word_pat.findall(ques.lower()) if t not in STOPWORDS and len(t) > 1]
        question_index.append({
            "section": s_key,
            "q_key": q_key,
            "question": ques,
            "answer": ans,
            "tokens": tokens
        })

# ======================
# Matching function
# ======================
def find_best_answer(user_msg):
    um = user_msg.lower().strip()
    # 1) ưu tiên faq_keywords (cụm từ dài trước)
    # scan faq_keywords keys sorted by length desc to prefer longer phrases
    for key in sorted(faq_keywords.keys(), key=lambda x: -len(x)):
        if key in um:
            return faq_keywords[key], None, None

    # 2) tokenize user message, remove stopwords/small tokens
    tokens = [t for t in _word_pat.findall(um) if t not in STOPWORDS and len(t) > 1]
    if not tokens:
        return None, None, None

    best = {"score": 0, "raw": 0, "entry": None}
    for entry in question_index:
        q_tokens = entry["tokens"]
        if not q_tokens:
            continue
        # count intersection
        raw = sum(1 for t in set(tokens) if t in q_tokens)
        # similarity ratio relative to question tokens
        ratio = raw / len(q_tokens)
        # prefer higher ratio, tie-breaker by raw matches
        if (ratio > best["score"]) or (ratio == best["score"] and raw > best["raw"]):
            best = {"score": ratio, "raw": raw, "entry": entry}

    # 3) decide threshold: require ratio >= 0.5 OR raw >= 2
    if best["entry"] and (best["score"] >= 0.5 or best["raw"] >= 2):
        e = best["entry"]
        return e["answer"], e["section"], e["q_key"]

    return None, None, None

# ======================
# ChatBot GUI
# ======================
class ChatBotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Chat FAQ")
        self.root.geometry("880x520")

        # ========== Khung chat (bên trái) ==========
        self.chat_frame = tk.Frame(root)
        self.chat_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.chat_display = scrolledtext.ScrolledText(self.chat_frame, wrap=tk.WORD, state="disabled", font=("Arial", 10))
        self.chat_display.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Tag styles (user = blue right, bot = green left)
        self.chat_display.tag_config("user", foreground="blue", justify="right")
        self.chat_display.tag_config("bot", foreground="green", justify="left")
        self.chat_display.tag_config("sys", foreground="gray", justify="left")

        # Thanh nhập chat
        self.entry_frame = tk.Frame(self.chat_frame)
        self.entry_frame.pack(fill=tk.X, padx=5, pady=5)

        self.entry = tk.Entry(self.entry_frame, font=("Arial", 10))
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.entry.bind("<Return>", lambda e: self.user_send())

        self.send_btn = tk.Button(self.entry_frame, text="Gửi", command=self.user_send)
        self.send_btn.pack(side=tk.RIGHT)

        # ========== Khung menu (bên phải) ==========
        self.menu_frame = tk.Frame(root, width=260, bg="white")
        self.menu_frame.pack(side=tk.RIGHT, fill=tk.Y)
        self.menu_frame.pack_propagate(False)

        # Tiêu đề menu (cố định)
        self.menu_title_frame = tk.Frame(self.menu_frame, bg="white")
        self.menu_title_frame.pack(fill=tk.X)
        tk.Label(self.menu_title_frame, text="Danh mục FAQ", font=("Arial", 12, "bold"), bg="white").pack(pady=6)

        # Nội dung thay đổi
        self.menu_content_frame = tk.Frame(self.menu_frame, bg="white")
        self.menu_content_frame.pack(fill=tk.BOTH, expand=True)

        # Hiện menu chính
        self.show_main_menu()
        self.display_message("Bot", "xin chào tôi có thể giúp gì", "bot")

    # ====== In tin nhắn ======
    def display_message(self, sender, message, tag="sys"):
        self.chat_display.config(state="normal")
        if tag == "user":
            self.chat_display.insert(tk.END, f"Bạn: {message}\n", "user")
        elif tag == "bot":
            self.chat_display.insert(tk.END, f"Bot: {message}\n", "bot")
        else:
            self.chat_display.insert(tk.END, f"{sender}: {message}\n", "sys")
        self.chat_display.config(state="disabled")
        self.chat_display.yview(tk.END)

    # ====== Người dùng gửi ======
    def user_send(self):
        user_msg = self.entry.get().strip()
        if not user_msg:
            return
        self.display_message("Bạn", user_msg, "user")
        self.entry.delete(0, tk.END)

        # Tìm câu trả lời
        answer, s_key, q_key = find_best_answer(user_msg)
        if answer:
            # nếu tìm được section+q_key, bạn có thể hiển thị câu hỏi gốc (tùy chọn)
            if s_key and q_key:
                # show question text (tùy chọn)
                ques_text = faq[s_key]["questions"][q_key][0]
                # hiển thị câu hỏi gốc như user đã hỏi (nếu muốn)
                # self.display_message("Bot", f'({ques_text})', "bot")
                pass
            self.display_message("Bot", answer, "bot")
        else:
            self.display_message("Bot", "Xin lỗi, tôi chưa có câu trả lời cho vấn đề này.", "bot")

    # ====== Hiển thị menu chính ======
    def show_main_menu(self):
        for widget in self.menu_content_frame.winfo_children():
            widget.destroy()

        for key, section in faq.items():
            tk.Button(
                self.menu_content_frame, text=section["name"], width=30,
                command=lambda k=key: self.show_questions(k)
            ).pack(pady=6, padx=8, fill=tk.X)

            # --- Thêm nút Thoát ---
        tk.Button(
            self.menu_content_frame, text="Thoát chương trình", fg="#FF6666",
            command=self.root.destroy  # đóng cửa sổ chính
        ).pack(pady=10)

    # ====== Hiển thị câu hỏi trong 1 mục ======
    def show_questions(self, section_key):
        for widget in self.menu_content_frame.winfo_children():
            widget.destroy()

        section = faq[section_key]
        tk.Label(self.menu_content_frame, text=section["name"], font=("Arial", 11, "bold"), bg="white").pack(pady=5)

        for q_key, (question, answer) in section["questions"].items():
            tk.Button(
                self.menu_content_frame, text=question, width=40,
                command=lambda q=question, a=answer: self.ask_question(q, a)
            ).pack(pady=4, padx=6, fill=tk.X)

        tk.Button(self.menu_content_frame, text="⬅ Quay lại menu", command=self.show_main_menu).pack(pady=10)

    # ====== Khi bấm câu hỏi ======
    def ask_question(self, question, answer):
        self.display_message("Bạn", question, "user")
        self.display_message("Bot", answer, "bot")


# ======================
# Chạy chương trình
# ======================
if __name__ == "__main__":
    root = tk.Tk()
    app = ChatBotApp(root)

    root.mainloop()
