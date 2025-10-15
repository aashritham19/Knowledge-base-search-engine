import gradio as gr

# Rule-based KB
stock_data = {
    "Tesla": "Tesla stock grew 30% in 2025 year-to-date.",
    "Microsoft": "Microsoft stock grew 15% in 2025.",
    "Nvidia": "Nvidia stock grew 45% in 2025.",
    "BYD": "BYD stock grew 20% in 2025.",
    "Alibaba": "Alibaba stock dropped 5% in 2025."
}

def get_kbs_list(kb_root_dir):
    return ["Stock KB"]

class Demo:
    def __init__(self):
        self.kb_root_dir = ''
        self.en_examples = [["Hello"], ["Explain the stock growth of Tesla this year."]]
        self.cn_examples = [["你好"], ["阿里巴巴2023年Q1净利润是多少?"]]

    # Rule-based answer
    def get_answer(self, query, chatbot, history, kb, search_engine):
        answer = "Sorry, I don't have data for that."
        for company in stock_data:
            if company.lower() in query.lower():
                answer = stock_data[company]
                break
        history = history + [[query, answer]]
        return history, history, ""

    @staticmethod
    def reset_history():
        return [], []

    def run(self):
        with gr.Blocks() as demo:
            chat_history = gr.State([])

            # English Tab
            with gr.Tab("English"):
                with gr.Row():
                    with gr.Column(scale=2):
                        en_input_text = gr.Textbox(show_label=False, placeholder="Ask a question...", container=False)
                        search_engine = gr.Radio(["Off", "On"], label="Search Engine", value="On")
                        kb_list = get_kbs_list(self.kb_root_dir)
                        select_kb = gr.Dropdown(kb_list, label="Knowledge Base",
                                                value=kb_list[0] if kb_list else None)
                        with gr.Accordion("Examples"):
                            gr.Examples(examples=self.en_examples,
                                        fn=lambda x: gr.Textbox.update(value=x[0]),
                                        inputs=en_input_text,
                                        outputs=en_input_text)
                    with gr.Column(scale=8):
                        chatbot = gr.Chatbot(height=400)
                        with gr.Row():
                            empty_btn = gr.Button("🗑️")
                            sub_btn = gr.Button("➡️")
                    sub_btn.click(self.get_answer,
                                  [en_input_text, chatbot, chat_history, select_kb, search_engine],
                                  [chatbot, chat_history, en_input_text])
                    empty_btn.click(self.reset_history, outputs=[chatbot, chat_history])
                    en_input_text.submit(self.get_answer,
                                         [en_input_text, chatbot, chat_history, select_kb, search_engine],
                                         [chatbot, chat_history, en_input_text])

            # Chinese Tab
            with gr.Tab("中文"):
                with gr.Row():
                    with gr.Column(scale=2):
                        cn_input_text = gr.Textbox(show_label=False, placeholder="输入问题...", container=False)
                        search_engine = gr.Radio(["关", "开"], label="搜索引擎", value="开")
                        kb_list = get_kbs_list(self.kb_root_dir)
                        select_kb = gr.Dropdown(kb_list, label="知识库",
                                                value=kb_list[0] if kb_list else None)
                        with gr.Accordion("示例问题"):
                            gr.Examples(examples=self.cn_examples,
                                        fn=lambda x: gr.Textbox.update(value=x[0]),
                                        inputs=cn_input_text,
                                        outputs=cn_input_text)
                    with gr.Column(scale=8):
                        chatbot = gr.Chatbot(height=400)
                        with gr.Row():
                            empty_btn = gr.Button("🗑️")
                            sub_btn = gr.Button("➡️")
                    sub_btn.click(self.get_answer,
                                  [cn_input_text, chatbot, chat_history, select_kb, search_engine],
                                  [chatbot, chat_history, cn_input_text])
                    empty_btn.click(self.reset_history, outputs=[chatbot, chat_history])
                    cn_input_text.submit(self.get_answer,
                                         [cn_input_text, chatbot, chat_history, select_kb, search_engine],
                                         [chatbot, chat_history, cn_input_text])

        demo.launch()

if __name__ == "__main__":
    Demo().run()
