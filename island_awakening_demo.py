from html import escape

import ipywidgets as widgets
from IPython.display import display


class RetreatDemo:
    def __init__(self, agent):
        self.agent = agent
        self.history = []
        self.bubbles = []
        self.busy = False

        self.chat = widgets.HTML()
        self.chat.add_class("ia-transcript")
        self.status = widgets.HTML()
        self.status.add_class("ia-status")
        self.question = widgets.Text(
            placeholder="اكتبي سؤالك هنا…",
            layout=widgets.Layout(flex="1 1 auto", min_width="0", width="auto"),
        )
        self.question.add_class("ia-input")
        self.send = self.button("إرسال", self.submit, "ia-send")
        self.reset = self.button("محادثة جديدة", self.clear, "ia-reset")
        self.prompts = [
            self.button("جدولي مع السيرفنق", lambda _: self.submit(
                text="أنا اخترت السيرفنق. وش عندي الساعة ١٠:٣٠ يوم ٢٣ يناير؟")),
            self.button("جدولي بدون سيرفنق", lambda _: self.submit(
                text="أنا ما اخترت السيرفنق. وش عندي الساعة ١٠:٣٠ يوم ٢٣ يناير؟")),
            self.button("الوجبات المشمولة", lambda _: self.submit(
                text="وش الوجبات المشمولة في الريتريت؟")),
        ]
        self.clear()

    @staticmethod
    def button(label, handler, style="ia-prompt"):
        button = widgets.Button(
            description=label, layout=widgets.Layout(width="auto", min_width="0")
        )
        button.add_class(style)
        button.on_click(handler)
        return button

    def clear(self, _=None):
        if self.busy:
            return
        self.history.clear()
        self.bubbles.clear()
        self.question.value = ""
        self.status.value = ""
        self.add_bubble(
            "هلا! أنا مساعد Island Awakening لريتريت Surf & Flow. "
            "اسأليني عن الجدول، السيرفنق أو وش يشمل الريتريت.",
            guest=False,
        )

    def add_bubble(self, message, guest, tools=None):
        speaker = "أنتِ" if guest else "Island Awakening"
        side = "ia-guest" if guest else "ia-assistant"
        tags = "".join(f"<code>{escape(name)}</code>" for name in (tools or []))
        footer = f'<div class="ia-tools">{tags}</div>' if tags else ""
        self.bubbles.append(
            f'<div class="ia-message {side}"><div class="ia-speaker">{speaker}</div>'
            f'<div dir="auto" class="ia-text">{escape(str(message))}</div>{footer}</div>'
        )
        self.chat.value = "".join(self.bubbles)

    def submit(self, _=None, *, text=None):
        question = (self.question.value if text is None else text).strip()
        if not question or self.busy:
            return

        self.busy = True
        controls = [self.question, self.send, self.reset, *self.prompts]
        for control in controls:
            control.disabled = True

        self.question.value = ""
        self.add_bubble(question, guest=True)
        self.status.value = '<span dir="rtl" role="status">جاري جلب الرد…</span>'

        try:
            trace = []
            answer = self.agent(question, tool_trace=trace, history=self.history[-12:])
            if not isinstance(answer, str):
                answer = "\n".join(
                    block.get("text", "") if isinstance(block, dict) else str(block)
                    for block in answer
                ).strip()
            if not answer:
                raise ValueError("Empty agent response")
            self.history.extend([("human", question), ("assistant", answer)])
            self.add_bubble(answer, guest=False, tools=[call["name"] for call in trace])
            self.status.value = ""
        except Exception as error:
            self.status.value = (
                '<span dir="rtl" role="alert">تعذّر جلب الرد. جرّبي مرة ثانية.</span>'
                f' <code>{escape(type(error).__name__)}</code>'
            )
        finally:
            self.busy = False
            for control in controls:
                control.disabled = False

    def render(self):
        cover = widgets.HTML(COVER)
        toolbar = widgets.HBox([self.reset], layout=widgets.Layout(
            justify_content="flex-end", width="100%"
        ))
        toolbar.add_class("ia-toolbar")
        suggestions = widgets.HBox(self.prompts, layout=widgets.Layout(
            flex_flow="row wrap", width="100%"
        ))
        suggestions.add_class("ia-suggestions")
        composer = widgets.HBox([self.question, self.send], layout=widgets.Layout(
            width="100%", align_items="stretch"
        ))
        composer.add_class("ia-composer")
        panel = widgets.VBox(
            [toolbar, self.chat, suggestions, composer, self.status],
            layout=widgets.Layout(width="100%", min_width="0"),
        )
        panel.add_class("ia-panel")
        page = widgets.VBox(
            [cover, panel],
            layout=widgets.Layout(width="100%", max_width="850px", margin="10px auto"),
        )
        page.add_class("ia-demo")
        display(page)


COVER = """
<style>
.ia-demo {
  --ia-sand: #f6f1e7;
  --ia-paper: #fffcf5;
  --ia-ink: #183633;
  --ia-sea: #16403b;
  --ia-edge: #dfdbce;
  color: var(--ia-ink);
  background: var(--ia-sand);
  border: 1px solid var(--ia-edge);
  border-radius: 26px;
  overflow: hidden;
  box-shadow: 0 14px 36px #18363316;
  font-family: system-ui, sans-serif;
}
.ia-demo .ia-cover {
  position: relative;
  background: linear-gradient(119deg,#123431 12%,#235650 72%,#3b6c5f);
  color: #fff8e9;
  padding: 30px 32px 33px;
  overflow: hidden;
}
.ia-demo .ia-cover::after {
  content: "";
  position: absolute;
  right: -65px;
  bottom: -145px;
  width: 330px;
  height: 270px;
  border: 1px solid #f5e6c366;
  border-radius: 50%;
  transform: rotate(-24deg);
  box-shadow: 0 0 0 20px #f5e6c315, 0 0 0 42px #f5e6c310, 0 0 0 65px #f5e6c30a;
  pointer-events: none;
}
.ia-demo .ia-brand { font-size: 12px; letter-spacing: .19em; font-weight: 600; }
.ia-demo .ia-title {
  font: 400 clamp(38px, 7vw, 62px)/.98 Georgia, serif;
  letter-spacing: -.055em;
  color: #fff8e9;
  margin: 12px 0 10px;
}
.ia-demo .ia-cover p { margin: 0; color: #e9e2ce; font-size: 13px; }
.ia-demo .ia-panel { box-sizing: border-box; padding: 14px 22px 18px; }
.ia-demo .ia-toolbar { margin-bottom: 4px; }
.ia-demo .ia-transcript {
  width: 100%;
  box-sizing: border-box;
}
.ia-demo .ia-transcript .widget-html-content {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 12px;
  padding: 8px 2px 14px;
}
.ia-demo .ia-message {
  box-sizing: border-box;
  max-width: min(90%, 590px);
  padding: 12px 15px;
  border-radius: 16px;
  background: var(--ia-paper);
  border: 1px solid var(--ia-edge);
  color: var(--ia-ink);
  overflow-wrap: anywhere;
}
.ia-demo .ia-guest { align-self: flex-end; background: #e1ece5; border-color: #cadfd2; }
.ia-demo .ia-speaker { color: #49635d; font-weight: 700; font-size: 11px; margin-bottom: 5px; }
.ia-demo .ia-text { white-space: pre-wrap; line-height: 1.6; font-size: 14px; }
.ia-demo .ia-tools { margin-top: 8px; }
.ia-demo .ia-tools code {
  display: inline-block;
  margin-right: 4px;
  border-radius: 4px;
  background: #edf0e7;
  color: #315b51;
  padding: 3px 6px;
  font-size: 10px;
}
.ia-demo .ia-suggestions { gap: 6px; margin: 2px 0 10px; }
.ia-demo .ia-composer { gap: 8px; }
.ia-demo button {
  box-shadow: none;
  border: 1px solid transparent;
  padding: 0 13px;
  margin: 0;
  font-family: system-ui, sans-serif;
  cursor: pointer;
}
.ia-demo button.ia-prompt, .ia-demo button.ia-reset {
  color: var(--ia-sea);
  background: transparent;
  border-color: #c9d3c7;
  border-radius: 999px;
  min-height: 32px;
}
.ia-demo button.ia-prompt:hover, .ia-demo button.ia-reset:hover { background: #e8eee5; }
.ia-demo button.ia-send {
  color: #fff8e9;
  background: var(--ia-sea);
  border-radius: 12px;
  min-height: 42px;
  padding: 0 19px;
}
.ia-demo button.ia-send:hover { background: #25594e; }
.ia-demo button:focus-visible, .ia-demo .ia-input input:focus-visible {
  outline: 2px solid #47796b;
  outline-offset: 2px;
}
.ia-demo button:disabled { opacity: .55; cursor: wait; }
.ia-demo .ia-input input {
  box-sizing: border-box;
  width: 100%;
  min-height: 42px;
  text-align: right;
  padding: 0 13px;
  border: 1px solid #c9d3c7;
  border-radius: 12px;
  background: var(--ia-paper);
  color: var(--ia-ink);
  font-size: 14px;
}
.ia-demo .ia-status { margin-top: 5px; color: #49635d; }
@media (max-width: 520px) {
  .ia-demo .ia-cover { padding: 24px 18px; }
  .ia-demo .ia-panel { padding: 12px; }
  .ia-demo .ia-message { max-width: 96%; }
}
</style>
<div class="ia-cover">
  <div class="ia-brand">ISLAND AWAKENING</div>
  <h2 class="ia-title">Surf &amp; Flow</h2>
  <p>Sri Lanka · 22–29 January 2027</p>
</div>
"""

if "ask_retreat_agent" not in globals():
    print("شغّلي خلية ask_retreat_agent أول، وبعدها شغّلي خلية الديمو مرة ثانية.")
else:
    retreat_demo = RetreatDemo(ask_retreat_agent)
    retreat_demo.render()
