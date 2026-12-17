#!/usr/bin/env python3
"""Landing temasında yasal sayfalar: landing/privacy.html ve landing/terms.html (5 dil, tek sayfada).
Gizlilik metni tek kaynaktan gelir: store/tools/privacy_page.py (T, DEVELOPER, EMAIL).
Kullanım şartları metni bu dosyada (TERMS). Geliştirici adı / e-posta / ülke privacy_page.py'deki değerlerden okunur.
Çalıştır (Clicker klasöründen): python3 landing/tools/legal_pages.py

Sayfa JavaScript'siz de okunur (bütün diller alt alta görünür; Google'ın denetleyicisi için güvenli);
JavaScript varsa yalnız seçili dil gösterilir. Dil: #tr / ?lang=tr / kayıtlı seçim / cihaz dili."""
import html
import importlib.util
import json
import os

LAND = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(LAND)
spec = importlib.util.spec_from_file_location("privacy_page", os.path.join(ROOT, "store", "tools", "privacy_page.py"))
pp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pp)

APP, DEV, EMAIL, UPDATED = pp.APP, pp.DEVELOPER, pp.EMAIL, pp.UPDATED
LANGS = ["tr", "en", "es", "pt", "ru"]
NAMES = {"tr": "Türkçe", "en": "English", "es": "Español", "pt": "Português", "ru": "Русский"}

UI = {
 "tr": dict(home="Ana sayfa", privacy="Gizlilik politikası", terms="Kullanım şartları", toc="İçindekiler", updated="Son güncelleme",
            top="Başa dön", note="Android için piksel sanat tycoon oyunu.", lang="Dil"),
 "en": dict(home="Home", privacy="Privacy policy", terms="Terms of use", toc="Contents", updated="Last updated",
            top="Back to top", note="A pixel-art tycoon game for Android.", lang="Language"),
 "es": dict(home="Inicio", privacy="Política de privacidad", terms="Condiciones de uso", toc="Contenido", updated="Última actualización",
            top="Volver arriba", note="Un juego tycoon en pixel art para Android.", lang="Idioma"),
 "pt": dict(home="Início", privacy="Política de privacidade", terms="Termos de uso", toc="Conteúdo", updated="Última atualização",
            top="Voltar ao topo", note="Um jogo tycoon em pixel art para Android.", lang="Idioma"),
 "ru": dict(home="Главная", privacy="Политика конфиденциальности", terms="Условия использования", toc="Содержание", updated="Последнее обновление",
            top="Наверх", note="Пиксельный тайкун для Android.", lang="Язык"),
}

# Kullanım şartları (öneri metin; hukuki danışmanlık değildir). Uygulanacak hukuk: Türkiye (öneri).
TERMS = {
"tr": [
 ("Kabul", f"{APP} oyununu ({pp.PKG}) indirerek veya oynayarak bu şartları kabul etmiş olursun. Kabul etmiyorsan oyunu kullanma. Oyunu {DEV} yayımlar."),
 ("Kullanım lisansı", "Sana oyunu kişisel ve ticari olmayan amaçlarla, kendi cihazlarında oynaman için devredilemez, münhasır olmayan, geri alınabilir bir lisans veriyoruz. Oyun satılmaz, lisanslanır."),
 ("Sanal ürünler ve satın almalar", "Oyun içi para, AI puanı, paketler ve görünüm temaları gibi sanal ürünlerin gerçek dünyada parasal değeri yoktur; nakde çevrilemez, devredilemez ve oyun dışında satılamaz. Satın almalar Google Play üzerinden yapılır ve Google Play'in şartları ile iade politikasına tabidir. Yasanın tanıdığı haklar saklı kalmak kaydıyla, kullanılmış tüketilebilir ürünler iade edilmez."),
 ("Reklamlar", "Oyun, ödül karşılığında isteğe bağlı olarak izlenebilen reklamlar içerebilir. Reklamlar Google AdMob tarafından sunulur; reklam verenlerin ürün ve hizmetlerinden biz sorumlu değiliz."),
 ("Kurallar", "Oyunu hile yazılımı, otomatik tıklayıcı veya değiştirilmiş sürümlerle oynamak; oyunu kopyalamak, tersine mühendislik yapmak, satmak veya kiralamak ve satın alma sistemini kötüye kullanmak yasaktır. Bu kuralları ihlal edenlerin satın alma ve ilerlemeleri geçersiz sayılabilir."),
 ("Fikri mülkiyet", f"Oyunun kodu, piksel sanatı, metinleri, adı ve logosu {DEV} ya da lisans verenlerine aittir. Yazı tipleri açık lisanslarla (SIL Open Font License) kullanılır."),
 ("Kayıtlar ve hizmetin sürekliliği", "Oyun ilerlemen cihazında saklanır; uygulamayı kaldırmak veya cihaz verilerini silmek ilerlemeni silebilir. Bulut kayıt (Google Play Games) isteğe bağlıdır. Oyunu güncelleyebilir, dengesini değiştirebilir, özellik ekleyip çıkarabilir veya yayından kaldırabiliriz."),
 ("Sorumluluk sınırı", "Oyun \"olduğu gibi\" sunulur; kesintisiz veya hatasız çalışacağı garanti edilmez. Yasanın izin verdiği ölçüde, oyunun kullanımından doğan dolaylı zararlardan sorumlu değiliz ve toplam sorumluluğumuz son 12 ayda oyuna ödediğin tutarla sınırlıdır. Bu sınırlar, yasanın tüketicilere tanıdığı vazgeçilemez hakları etkilemez."),
 ("Gizlilik", "Kişisel verilerin nasıl işlendiği Gizlilik politikasında anlatılır."),
 ("Değişiklikler ve uygulanacak hukuk", "Bu şartları güncelleyebiliriz; güncel sürüm bu sayfada yayımlanır ve yayımlandığı tarihten sonra oyunu kullanmaya devam etmen değişiklikleri kabul ettiğin anlamına gelir. Bu şartlara Türkiye Cumhuriyeti hukuku uygulanır; yaşadığın ülkenin zorunlu tüketici hakları saklıdır."),
 ("İletişim", f"Soruların için: {EMAIL}"),
],
"en": [
 ("Acceptance", f"By downloading or playing {APP} ({pp.PKG}) you agree to these terms. If you do not agree, do not use the game. The game is published by {DEV}."),
 ("License", "We grant you a personal, non-commercial, non-transferable, non-exclusive and revocable license to play the game on your own devices. The game is licensed, not sold."),
 ("Virtual items and purchases", "Virtual items such as in-game money, AI points, packs and visual themes have no real-world monetary value; they cannot be exchanged for cash, transferred or sold outside the game. Purchases are made through Google Play and are subject to Google Play's terms and refund policy. Without affecting your statutory rights, consumable items that have been used are not refundable."),
 ("Ads", "The game may contain ads that you can choose to watch for a reward. Ads are served by Google AdMob; we are not responsible for advertisers' products or services."),
 ("Rules", "You may not play with cheat software, auto-clickers or modified versions; copy, reverse engineer, sell or rent the game; or abuse the purchase system. Purchases and progress of players who break these rules may be voided."),
 ("Intellectual property", f"The game's code, pixel art, texts, name and logo belong to {DEV} or its licensors. Fonts are used under open licenses (SIL Open Font License)."),
 ("Saves and availability", "Your progress is stored on your device; uninstalling the app or clearing its data may delete it. Cloud save (Google Play Games) is optional. We may update the game, change its balance, add or remove features, or withdraw it."),
 ("Limitation of liability", "The game is provided \"as is\" without any guarantee that it will run without interruption or errors. To the extent permitted by law, we are not liable for indirect damages arising from your use of the game, and our total liability is limited to the amount you paid for the game in the last 12 months. These limits do not affect consumer rights that cannot be waived by law."),
 ("Privacy", "How we handle personal data is explained in the Privacy policy."),
 ("Changes and governing law", "We may update these terms; the current version is published on this page, and continuing to use the game after it is published means you accept the changes. These terms are governed by the laws of the Republic of Türkiye, without affecting the mandatory consumer rights of your country of residence."),
 ("Contact", f"For questions: {EMAIL}"),
],
"es": [
 ("Aceptación", f"Al descargar o jugar {APP} ({pp.PKG}) aceptas estas condiciones. Si no las aceptas, no uses el juego. El juego lo publica {DEV}."),
 ("Licencia", "Te otorgamos una licencia personal, no comercial, intransferible, no exclusiva y revocable para jugar en tus propios dispositivos. El juego se licencia, no se vende."),
 ("Objetos virtuales y compras", "Los objetos virtuales, como el dinero del juego, los puntos de IA, los paquetes y los temas visuales, no tienen valor monetario real; no se pueden canjear por dinero, transferir ni vender fuera del juego. Las compras se realizan a través de Google Play y se rigen por sus condiciones y su política de reembolsos. Sin perjuicio de tus derechos legales, los artículos consumibles ya utilizados no son reembolsables."),
 ("Anuncios", "El juego puede incluir anuncios que puedes ver de forma opcional a cambio de una recompensa. Los anuncios los sirve Google AdMob; no somos responsables de los productos o servicios de los anunciantes."),
 ("Normas", "No está permitido jugar con trampas, autoclickers o versiones modificadas; copiar, aplicar ingeniería inversa, vender o alquilar el juego; ni abusar del sistema de compras. Las compras y el progreso de quienes incumplan estas normas pueden anularse."),
 ("Propiedad intelectual", f"El código, el pixel art, los textos, el nombre y el logotipo del juego pertenecen a {DEV} o a sus licenciantes. Las fuentes se usan con licencias abiertas (SIL Open Font License)."),
 ("Partidas y disponibilidad", "Tu progreso se guarda en tu dispositivo; desinstalar la aplicación o borrar sus datos puede eliminarlo. El guardado en la nube (Google Play Juegos) es opcional. Podemos actualizar el juego, cambiar su equilibrio, añadir o quitar funciones o retirarlo."),
 ("Limitación de responsabilidad", "El juego se ofrece \"tal cual\", sin garantía de funcionamiento ininterrumpido o sin errores. En la medida permitida por la ley, no somos responsables de daños indirectos derivados del uso del juego, y nuestra responsabilidad total se limita a lo que hayas pagado por el juego en los últimos 12 meses. Estos límites no afectan a los derechos del consumidor irrenunciables por ley."),
 ("Privacidad", "Cómo tratamos los datos personales se explica en la Política de privacidad."),
 ("Cambios y ley aplicable", "Podemos actualizar estas condiciones; la versión vigente se publica en esta página y seguir usando el juego después de su publicación implica aceptar los cambios. Estas condiciones se rigen por las leyes de la República de Turquía, sin perjuicio de los derechos imperativos del consumidor de tu país de residencia."),
 ("Contacto", f"Para consultas: {EMAIL}"),
],
"pt": [
 ("Aceitação", f"Ao baixar ou jogar {APP} ({pp.PKG}), você concorda com estes termos. Se não concordar, não use o jogo. O jogo é publicado por {DEV}."),
 ("Licença", "Concedemos a você uma licença pessoal, não comercial, intransferível, não exclusiva e revogável para jogar em seus próprios dispositivos. O jogo é licenciado, não vendido."),
 ("Itens virtuais e compras", "Itens virtuais, como dinheiro do jogo, pontos de IA, pacotes e temas visuais, não têm valor monetário real; não podem ser trocados por dinheiro, transferidos nem vendidos fora do jogo. As compras são feitas pelo Google Play e seguem os termos e a política de reembolso do Google Play. Sem prejuízo dos seus direitos legais, itens consumíveis já usados não são reembolsáveis."),
 ("Anúncios", "O jogo pode conter anúncios que você escolhe assistir em troca de uma recompensa. Os anúncios são exibidos pelo Google AdMob; não somos responsáveis pelos produtos ou serviços dos anunciantes."),
 ("Regras", "Não é permitido jogar com trapaças, auto-clickers ou versões modificadas; copiar, fazer engenharia reversa, vender ou alugar o jogo; nem abusar do sistema de compras. Compras e progresso de quem violar estas regras podem ser anulados."),
 ("Propriedade intelectual", f"O código, a pixel art, os textos, o nome e o logotipo do jogo pertencem a {DEV} ou aos seus licenciadores. As fontes são usadas sob licenças abertas (SIL Open Font License)."),
 ("Progresso e disponibilidade", "Seu progresso fica salvo no seu dispositivo; desinstalar o app ou limpar seus dados pode apagá-lo. O salvamento na nuvem (Google Play Games) é opcional. Podemos atualizar o jogo, mudar seu equilíbrio, adicionar ou remover recursos ou retirá-lo."),
 ("Limitação de responsabilidade", "O jogo é oferecido \"no estado em que se encontra\", sem garantia de funcionamento ininterrupto ou sem erros. Na medida permitida por lei, não respondemos por danos indiretos decorrentes do uso do jogo, e nossa responsabilidade total se limita ao valor que você pagou pelo jogo nos últimos 12 meses. Esses limites não afetam direitos do consumidor que não podem ser renunciados por lei."),
 ("Privacidade", "Como tratamos dados pessoais está explicado na Política de privacidade."),
 ("Alterações e lei aplicável", "Podemos atualizar estes termos; a versão atual é publicada nesta página, e continuar usando o jogo após a publicação significa aceitar as mudanças. Estes termos são regidos pelas leis da República da Turquia, sem prejuízo dos direitos obrigatórios do consumidor do seu país de residência."),
 ("Contato", f"Para dúvidas: {EMAIL}"),
],
"ru": [
 ("Принятие условий", f"Скачивая или запуская {APP} ({pp.PKG}), вы соглашаетесь с этими условиями. Если вы не согласны, не используйте игру. Издатель игры — {DEV}."),
 ("Лицензия", "Мы предоставляем вам личную, некоммерческую, непередаваемую, неисключительную и отзывную лицензию на игру на ваших устройствах. Игра лицензируется, а не продаётся."),
 ("Виртуальные предметы и покупки", "Виртуальные предметы — игровые деньги, очки ИИ, наборы и оформления — не имеют реальной денежной ценности; их нельзя обменять на деньги, передать или продать вне игры. Покупки совершаются через Google Play и регулируются его условиями и правилами возврата. Без ущерба для ваших законных прав использованные расходуемые предметы не возвращаются."),
 ("Реклама", "В игре может быть реклама, которую можно добровольно посмотреть ради награды. Рекламу показывает Google AdMob; мы не отвечаем за товары и услуги рекламодателей."),
 ("Правила", "Запрещено играть с читами, автокликерами или изменёнными версиями; копировать, декомпилировать, продавать или сдавать игру в аренду; злоупотреблять системой покупок. Покупки и прогресс нарушителей могут быть аннулированы."),
 ("Интеллектуальная собственность", f"Код, пиксель-арт, тексты, название и логотип игры принадлежат {DEV} или его лицензиарам. Шрифты используются по открытым лицензиям (SIL Open Font License)."),
 ("Сохранения и доступность", "Прогресс хранится на вашем устройстве; удаление приложения или очистка его данных может его стереть. Облачное сохранение (Google Play Игры) необязательно. Мы можем обновлять игру, менять баланс, добавлять и убирать функции или снять игру с публикации."),
 ("Ограничение ответственности", "Игра предоставляется «как есть», без гарантии бесперебойной и безошибочной работы. В пределах, допускаемых законом, мы не отвечаем за косвенный ущерб от использования игры, а наша общая ответственность ограничена суммой, уплаченной вами за игру за последние 12 месяцев. Эти ограничения не затрагивают права потребителей, от которых нельзя отказаться по закону."),
 ("Конфиденциальность", "Порядок обработки персональных данных описан в Политике конфиденциальности."),
 ("Изменения и применимое право", "Мы можем обновлять эти условия; актуальная версия публикуется на этой странице, и продолжение игры после публикации означает согласие с изменениями. Условия регулируются законодательством Турецкой Республики без ущерба для обязательных прав потребителей страны вашего проживания."),
 ("Контакты", f"По вопросам пишите: {EMAIL}"),
],
}

SPR = json.load(open(os.path.join(LAND, "img", "sprites.json")))
e = html.escape


def page(kind):
    """kind: 'privacy' | 'terms'"""
    arts = []
    for l in LANGS:
        u = UI[l]
        if kind == "privacy":
            title, _upd, secs = pp.T[l]
        else:
            title, secs = u["terms"], TERMS[l]
        toc = "".join(f'<li><a href="#{l}-{i + 1}">{e(h)}</a></li>' for i, (h, _) in enumerate(secs))
        body = "".join(
            f'<div class="lsec pxbox" id="{l}-{i + 1}"><h3><span class="n">{i + 1}</span>{e(h)}</h3><p>{e(p)}</p></div>'
            for i, (h, p) in enumerate(secs))
        arts.append(f'''<article class="doc" data-lang="{l}" lang="{l}">
  <div class="legal-head"><h1>{e(title)}</h1><p class="upd">{e(APP)} · {e(u["updated"])}: {UPDATED}</p></div>
  <div class="legal-grid">
    <nav class="toc pxbox" aria-label="{e(u["toc"])}"><b>{e(u["toc"])}</b><ol>{toc}</ol></nav>
    <div class="legal-body">{body}</div>
  </div>
</article>''')
    other = "terms" if kind == "privacy" else "privacy"
    page_title = {"privacy": "Privacy Policy", "terms": "Terms of Use"}[kind]
    opts = "".join(f'<option value="{l}">{NAMES[l]}</option>' for l in LANGS)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(APP)}: {page_title}</title>
<meta name="theme-color" content="#0d1122">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="stylesheet" href="css/site.css">
</head>
<body class="legal">
<header>
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/icon.png" alt="">{e(APP)}</a>
    <nav aria-label="menu">
      <a href="index.html" data-ui="home">{e(UI["en"]["home"])}</a>
      <a href="{other}.html" data-ui="{other}" class="other">{e(UI["en"][other])}</a>
      <label for="lang" style="position:absolute;left:-9999px" data-ui="lang">Language</label>
      <select id="lang" class="lang">{opts}</select>
    </nav>
  </div>
</header>
<section class="legal-hero" aria-hidden="true">
  <div class="stars" id="stars"></div>
  <div class="ground"><div class="row" id="groundRow"></div><div class="grass"></div></div>
</section>
<main class="wrap legal-main" id="top">
{chr(10).join(arts)}
</main>
<footer>
  <div class="wrap">
    <span>© 2026 {e(APP)}</span>
    <a href="privacy.html" class="fl" data-ui="privacy">{e(UI["en"]["privacy"])}</a>
    <a href="terms.html" class="fl" data-ui="terms">{e(UI["en"]["terms"])}</a>
    <a href="#top" data-ui="top">{e(UI["en"]["top"])}</a>
    <span data-ui="note">{e(UI["en"]["note"])}</span>
  </div>
</footer>
<script>
const UI = {json.dumps(UI, ensure_ascii=False)};
const SPR = {json.dumps(SPR)};
const LANGS = {json.dumps(LANGS)};
document.body.classList.add("js");
function sprite(el, name, scale) {{
  const s = SPR[name];
  el.style.setProperty("--w", (s.w * scale) + "px");
  el.style.width = (s.w * scale) + "px"; el.style.height = (s.h * scale) + "px";
  el.style.backgroundImage = `url(img/${{name}}.png)`;
  el.style.backgroundSize = `${{s.w * scale * s.n}}px ${{s.h * scale}}px`;
  el.style.animationDelay = (-Math.random() * 2).toFixed(2) + "s";
}}
(function () {{
  const box = document.getElementById("stars"); let seed = 11;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 40; i++) {{ const s = document.createElement("i"); s.style.left = (rnd() * 100).toFixed(2) + "%"; s.style.top = (rnd() * 60).toFixed(2) + "%"; if (rnd() < .3) s.className = "b"; box.appendChild(s); }}
  const row = document.getElementById("groundRow");
  for (const n of ["solar","cooler4","dc3","turbine","cooler4","dc4","cooler4","dc3","turbine","cooler4","campus3","solar"]) {{
    const el = document.createElement("span"); el.className = "spr"; sprite(el, n, 2); row.appendChild(el);
  }}
}})();
function pick() {{
  const h = location.hash.slice(1, 3);
  if (LANGS.includes(h)) return h;
  const q = new URLSearchParams(location.search).get("lang");
  if (LANGS.includes(q)) return q;
  try {{ const s = localStorage.getItem("zat_lang"); if (LANGS.includes(s)) return s; }} catch (e) {{}}
  for (const l of navigator.languages || [navigator.language || "en"]) {{ const k = l.slice(0, 2).toLowerCase(); if (LANGS.includes(k)) return k; }}
  return "en";
}}
function apply(l) {{
  document.documentElement.lang = l;
  document.getElementById("lang").value = l;
  document.querySelectorAll(".doc").forEach(a => a.classList.toggle("on", a.dataset.lang === l));
  document.querySelectorAll("[data-ui]").forEach(el => el.textContent = UI[l][el.dataset.ui]);
  document.querySelectorAll("header a.other, footer a.fl").forEach(a => a.href = a.getAttribute("href").split("#")[0] + "#" + l);
  document.querySelector('header a[href^="index.html"]').href = "index.html?lang=" + l;
  document.querySelector("a.brand").href = "index.html?lang=" + l;
  document.title = "{e(APP)}: " + document.querySelector(".doc.on h1").textContent;
}}
document.getElementById("lang").addEventListener("change", ev => {{
  try {{ localStorage.setItem("zat_lang", ev.target.value); }} catch (e) {{}}
  history.replaceState(null, "", "#" + ev.target.value);
  apply(ev.target.value);
}});
window.addEventListener("hashchange", () => {{ const h = location.hash.slice(1, 3); if (LANGS.includes(h)) apply(h); }});
apply(pick());
// #tr gibi yalnız dil seçen bağlantı: sayfa başından açılsın (#tr-3 gibi bölüm bağlantısı ise o bölüme gider)
if (/^#[a-z]{{2}}$/.test(location.hash)) {{ history.scrollRestoration = "manual"; addEventListener("load", () => scrollTo(0, 0)); scrollTo(0, 0); }}
</script>
</body>
</html>
'''


if __name__ == "__main__":
    for kind in ["privacy", "terms"]:
        out = os.path.join(LAND, kind + ".html")
        open(out, "w", encoding="utf-8").write(page(kind))
        print("yazıldı:", out)
