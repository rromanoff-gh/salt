import base64
from pathlib import Path

photo = base64.b64encode(
    Path("/home/rmx/www/salt/public/images/menu-restaurant.jpg").read_bytes()
).decode()
src = f"data:image/jpeg;base64,{photo}"

html = r"""
<section id="menu-options-2" class="mo">
  <p class="vis-sr-only">Десять карточек меню с фото. Текущий вариант последний и самый слабый. Нажмите карточку, чтобы выбрать.</p>
  <p class="mo-pick" id="mo-pick">Не выбран</p>
  <div class="mo-list">
    <button type="button" class="mo-item" data-n="1" aria-pressed="false">
      <span class="mo-num">1. Кино — фото целиком, имя внизу</span>
      <span class="mo-card">
        <img class="mo-img" alt="" />
        <span class="mo-g mo-g-bot"></span>
        <span class="mo-c mo-end"><span class="mo-t">Ресторан Соль</span></span>
      </span>
    </button>
    <button type="button" class="mo-item" data-n="2" aria-pressed="false">
      <span class="mo-num">2. Афиша — крупное имя, фото открыто</span>
      <span class="mo-card">
        <img class="mo-img" alt="" />
        <span class="mo-g mo-g-soft"></span>
        <span class="mo-c mo-end"><span class="mo-t mo-t-lg">Ресторан Соль</span></span>
      </span>
    </button>
    <button type="button" class="mo-item" data-n="3" aria-pressed="false">
      <span class="mo-num">3. Подпись как у кадра</span>
      <span class="mo-card">
        <img class="mo-img" alt="" />
        <span class="mo-g mo-g-bot"></span>
        <span class="mo-c mo-end mo-spread">
          <span class="mo-t mo-t-sm">Ресторан Соль</span>
          <span class="mo-k">меню</span>
        </span>
      </span>
    </button>
    <button type="button" class="mo-item" data-n="4" aria-pressed="false">
      <span class="mo-num">4. Имя сверху, бар виден</span>
      <span class="mo-card">
        <img class="mo-img" alt="" />
        <span class="mo-g mo-g-top"></span>
        <span class="mo-c mo-top"><span class="mo-t">Ресторан Соль</span></span>
      </span>
    </button>
    <button type="button" class="mo-item" data-n="5" aria-pressed="false">
      <span class="mo-num">5. Узкая плашка, максимум фото</span>
      <span class="mo-card">
        <img class="mo-img" alt="" />
        <span class="mo-strip">
          <span class="mo-t mo-t-sm">Ресторан Соль</span>
          <span class="mo-arr">→</span>
        </span>
      </span>
    </button>
    <button type="button" class="mo-item" data-n="6" aria-pressed="false">
      <span class="mo-num">6. Имя по центру кадра</span>
      <span class="mo-card">
        <img class="mo-img" alt="" />
        <span class="mo-g mo-g-vign"></span>
        <span class="mo-c mo-mid"><span class="mo-t">Ресторан Соль</span></span>
      </span>
    </button>
    <button type="button" class="mo-item" data-n="7" aria-pressed="false">
      <span class="mo-num">7. Номер тихо, фото главное</span>
      <span class="mo-card">
        <img class="mo-img" alt="" />
        <span class="mo-g mo-g-bot"></span>
        <span class="mo-idx">01</span>
        <span class="mo-c mo-end"><span class="mo-t">Ресторан Соль</span></span>
      </span>
    </button>
    <button type="button" class="mo-item" data-n="8" aria-pressed="false">
      <span class="mo-num">8. Только фото и тонкая рамка</span>
      <span class="mo-card">
        <img class="mo-img" alt="" />
        <span class="mo-g mo-g-bot"></span>
        <span class="mo-c mo-end"><span class="mo-t mo-t-sm">Ресторан Соль</span></span>
      </span>
    </button>
    <button type="button" class="mo-item" data-n="9" aria-pressed="false">
      <span class="mo-num">9. Текст-ссылка, без кнопки-коробки</span>
      <span class="mo-card">
        <img class="mo-img" alt="" />
        <span class="mo-g mo-g-left"></span>
        <span class="mo-c">
          <span class="mo-t">Ресторан Соль</span>
          <span class="mo-link">Открыть меню</span>
        </span>
      </span>
    </button>
    <button type="button" class="mo-item" data-n="10" aria-pressed="false">
      <span class="mo-num">10. Текущий — хуже всех: закрывает фото</span>
      <span class="mo-card">
        <img class="mo-img" alt="" />
        <span class="mo-c mo-heavy">
          <span class="mo-k">Меню</span>
          <span class="mo-t">Ресторан Соль</span>
          <span class="mo-btn">Открыть</span>
        </span>
        <span class="mo-corn mo-tl"></span><span class="mo-corn mo-tr"></span>
        <span class="mo-corn mo-bl"></span><span class="mo-corn mo-br"></span>
      </span>
    </button>
  </div>
</section>
<style>
#menu-options-2.mo { color: #f4f1ec; }
#menu-options-2 .mo-pick { margin: 0 0 12px; font: 500 13px/1.3 ui-sans-serif, system-ui, sans-serif; }
#menu-options-2 .mo-list { display: grid; gap: 22px; }
#menu-options-2 .mo-item {
  display: grid; gap: 8px; padding: 0; border: 0; background: none;
  color: inherit; text-align: left; cursor: pointer; font: inherit;
}
#menu-options-2 .mo-item[aria-pressed="true"] .mo-card {
  outline: 2px solid #ffb15a; outline-offset: 3px;
}
#menu-options-2 .mo-num {
  font: 500 12px/1.3 ui-sans-serif, system-ui, sans-serif; color: #8a8680;
}
#menu-options-2 .mo-card {
  position: relative; display: block; width: 100%;
  aspect-ratio: 390 / 275; overflow: hidden; border-radius: 14px;
  background: #0a0a0a; border: 1px solid rgba(255, 106, 0, 0.32);
}
#menu-options-2 .mo-img {
  position: absolute; inset: 0; width: 100%; height: 100%;
  object-fit: cover; object-position: 50% 40%;
}
#menu-options-2 .mo-g { position: absolute; inset: 0; pointer-events: none; }
#menu-options-2 .mo-g-bot { background: linear-gradient(180deg, transparent 42%, rgba(5,4,3,.82) 100%); }
#menu-options-2 .mo-g-soft { background: linear-gradient(180deg, transparent 55%, rgba(5,4,3,.7) 100%); }
#menu-options-2 .mo-g-top { background: linear-gradient(180deg, rgba(5,4,3,.72) 0%, transparent 48%); }
#menu-options-2 .mo-g-vign { background: radial-gradient(ellipse at 50% 50%, transparent 30%, rgba(5,4,3,.55) 100%); }
#menu-options-2 .mo-g-left { background: linear-gradient(90deg, rgba(5,4,3,.55) 0%, transparent 58%); }
#menu-options-2 .mo-c {
  position: absolute; inset: 0; z-index: 1;
  display: flex; flex-direction: column; justify-content: center; padding: 18px 20px;
}
#menu-options-2 .mo-end { justify-content: flex-end; }
#menu-options-2 .mo-top { justify-content: flex-start; }
#menu-options-2 .mo-mid { align-items: center; text-align: center; justify-content: center; }
#menu-options-2 .mo-spread { flex-direction: row; align-items: flex-end; justify-content: space-between; }
#menu-options-2 .mo-heavy {
  background: linear-gradient(90deg, rgba(8,4,2,.86) 0%, rgba(8,4,2,.35) 50%, transparent 100%);
}
#menu-options-2 .mo-k {
  font: 500 10px/1 ui-monospace, monospace; letter-spacing: .18em;
  text-transform: uppercase; color: #ff8a1a;
}
#menu-options-2 .mo-t {
  font: 700 22px/1.05 ui-sans-serif, system-ui, sans-serif;
  text-shadow: 0 2px 12px rgba(0,0,0,.7);
}
#menu-options-2 .mo-t-sm { font-size: 17px; }
#menu-options-2 .mo-t-lg { font-size: 28px; }
#menu-options-2 .mo-btn {
  margin-top: 12px; width: max-content; padding: 6px 10px;
  border: 1px solid #ff6a00; border-radius: 6px;
  font: 500 10px/1 ui-monospace, monospace; letter-spacing: .12em;
  text-transform: uppercase; color: #ff8a1a;
}
#menu-options-2 .mo-link {
  margin-top: 8px; width: max-content;
  font: 500 11px/1 ui-monospace, monospace; letter-spacing: .12em;
  text-transform: uppercase; color: #ffb15a;
  border-bottom: 1px solid rgba(255,177,90,.45);
}
#menu-options-2 .mo-arr { color: #ffb15a; font-size: 18px; }
#menu-options-2 .mo-idx {
  position: absolute; top: 12px; left: 16px; z-index: 2;
  font: 500 11px/1 ui-monospace, monospace; letter-spacing: .16em; color: #ffb15a;
}
#menu-options-2 .mo-strip {
  position: absolute; left: 0; right: 0; bottom: 0; z-index: 1;
  display: flex; align-items: center; justify-content: space-between;
  padding: 10px 16px; background: rgba(8,5,3,.72);
}
#menu-options-2 .mo-corn { position: absolute; width: 12px; height: 12px; z-index: 2; }
#menu-options-2 .mo-tl { top: 8px; left: 8px; border-top: 1.5px solid #ff6a00; border-left: 1.5px solid #ff6a00; }
#menu-options-2 .mo-tr { top: 8px; right: 8px; border-top: 1.5px solid #ff6a00; border-right: 1.5px solid #ff6a00; }
#menu-options-2 .mo-bl { bottom: 8px; left: 8px; border-bottom: 1.5px solid #ff6a00; border-left: 1.5px solid #ff6a00; }
#menu-options-2 .mo-br { bottom: 8px; right: 8px; border-bottom: 1.5px solid #ff6a00; border-right: 1.5px solid #ff6a00; }
</style>
<script>
(function () {
  var root = document.getElementById("menu-options-2");
  if (!root) return;
  var src = "__SRC__";
  root.querySelectorAll(".mo-img").forEach(function (img) { img.src = src; });
  var pick = root.querySelector("#mo-pick");
  var items = root.querySelectorAll(".mo-item");
  var names = {
    "1": "1. Кино",
    "2": "2. Афиша",
    "3": "3. Подпись кадра",
    "4": "4. Имя сверху",
    "5": "5. Узкая плашка",
    "6": "6. Имя в центре",
    "7": "7. Тихий номер",
    "8": "8. Только фото",
    "9": "9. Текстовая ссылка",
    "10": "10. Текущий"
  };
  items.forEach(function (btn) {
    btn.addEventListener("click", function () {
      items.forEach(function (b) { b.setAttribute("aria-pressed", "false"); });
      btn.setAttribute("aria-pressed", "true");
      pick.textContent = "Выбран: " + names[btn.getAttribute("data-n")];
    });
  });
})();
</script>
"""

html = html.replace("__SRC__", src)
out = Path(
    "/mnt/c/Users/rommi/.grok/agent-host-daemon/cursor_agent_stores/"
    "20c56911-7ea6-4a7a-8e21-05a04b967354/files/visualizations/menu-card-better.html"
)
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html.strip() + "\n", encoding="utf-8")
print(out, out.stat().st_size)
