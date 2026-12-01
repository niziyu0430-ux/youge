"""杀手寓言 Manga Build Roguelike Steam Windows 正式版本问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'FMANGA_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam Windows 正式版商店与中文说明",
           "https://store.steampowered.com/app/3187880/The_Fable_Manga_Build_Roguelike/?l=schinese",
           "简中正式名、单人、三位角色、残局解谜、每页的漫画格形状与效果、破页规则和小游戏分数报名。",
           "同名漫画、电影和独立试玩不计入。"),
    source("PANEL", "讲谈社官方产品页的漫画页、读序和破页",
           "https://creatorslab.kodansha.co.jp/products/2650/",
           "漫画格从右上向左下触发，形状与顺序影响拼页；破损格无法再摆。",
           "只问版面和次序，不输出任何实战技巧。"),
    source("PUZZLE", "Steam 正式版的解谜与本体小游戏",
           "https://store.steampowered.com/app/3187880/The_Fable_Manga_Build_Roguelike/?l=schinese",
           "解谜给定一组格子且限同一页。普通流程有独立小游戏，高分有机会获得漫画格。",
           "不承诺固定收益，不给谜题答案或喝酒建议。"),
    source("PLAY", "Steam 正式版玩家实录式评测",
           "https://steamcommunity.com/app/3187880/reviews/?browsefilter=toprated",
           "Straginski、Lysamus 实际玩过后描述普通流程分路，店内删、买格及胶带修页，有限拼版空间和角色选择。",
           "玩家体验为正式版机制字段的补充，不猜定价、解锁公式或特定组合。", "firsthand"),
    source("STREET", "官方简中像素商店街与空白漫画页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3187880/72e8dc56aba5060e9de3461de599e72a30aca90e/ss_72e8dc56aba5060e9de3461de599e72a30aca90e.1920x1080.jpg?t=1782883581",
           "可见五页目标、空白方格区、手中不同形状漫画格、行动开始、重新组合、重新抽取和修复分页。",
           "只使用按钮和图像，不假定资源充足。"),
    source("SELECT", "官方简中人物与难度选择",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3187880/a4d906d779a068744b909f5efb648276f16276de/ss_a4d906d779a068744b909f5efb648276f16276de.1920x1080.jpg?t=1782883581",
           "明、洋子、铃木；普通与专家；页数最高纪录和专家解锁行、开始。",
           "不宣称未来版本固定页数，解锁内容限亲历。"),
    source("SCORE", "官方简中小游戏说明和分档",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3187880/d5243572bd41b65d6afdd807cdd34c28fe40d3f1/ss_d5243572bd41b65d6afdd807cdd34c28fe40d3f1.1920x1080.jpg?t=1782883581",
           "小游戏 NO.05 说明有答对数量区间、颜色印章、记忆顺序、挑战开始和漫画出处。",
           "只问屏幕记忆、分档、漫画格体验，不给酒精使用建议。"),
    source("FOREST", "官方简中林地破页实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3187880/158e010aea74a672e442feb05fc93f22d0ccedda/ss_158e010aea74a672e442feb05fc93f22d0ccedda.1920x1080.jpg?t=1782883581",
           "像素林地，分镜有两处黑洞、场上目标限页、下栏可见闪步小格、带加号的格、修复分页和重新组合。",
           "只问游戏格子、效果读法与反馈。"),
    source("CHAT", "洋子与河合的官方像素对白实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3187880/3bc898732a30a7d2a8bf5504cd71ccbb7062c7a5/ss_3bc898732a30a7d2a8bf5504cd71ccbb7062c7a5.1920x1080.jpg?t=1782883581",
           "中间两人，顶部有河合的称呼和对白，右上数字区。",
           "只回顾戏剧对白、表情和画法。"),
]


GROUPS = [
    ("先放哪一格", "在有限页面中优先处理形状或想先看到的效果", [
        ("纸是空的", "商店街第一张页还是空白，你拿到长条和小方格。先放哪个？",
         [("先给长条找个放得下的位置", "p"), ("先摆想先看到的那一格", "b")], "STREET PANEL"),
        ("拐角不好塞", "手里有个拐角格，你怎么开始拼这一页？",
         [("先放拐角格，剩下用小格补", "p"), ("先排好两个想连起来看的格", "b")], "STREET PANEL"),
        ("抽到两个闪步", "林地这一页抽到两个“闪步”。你想怎么留位置？",
         [("先安排一个，看看剩下的形状能不能接上", "p"), ("两个都摆进去，试试连续触发", "b")], "FOREST PANEL"),
    ]),
    ("漫画读序", "核对开始前的版面顺序或立即看结果", [
        ("已经拼出一页", "漫画格摆好了，你还没点“行动开始”。这时做什么？",
         [("从右上往左下扫一遍，再开始", "navigation_information_review"), ("点开始，看看刚拼出来是什么样", "f")], "STREET PANEL"),
        ("两格效果换顺序", "两个格子都放得下，换位置就会换触发顺序。你怎么试？",
         [("先按漫画读序推一遍", "p"), ("把两格对调，看看这一页跑起来怎样", "t")], "PANEL STREET"),
        ("翻到下一张", "下一张页又抽到熟悉的两格。你还用刚才的搭配吗？",
         [("先沿用刚跑顺的读序", "f"), ("有空间就换个顺序看效果", "i")], "PANEL STREET"),
    ]),
    ("纸上有破洞", "页面空间不完整时决定绕开、修补或重排", [
        ("孔在中间", "新一页中间破了，手里的大格放不下。你先试什么？",
         [("换小形状，绕过缺口拼一页", "p"), ("手里有修复机会，就先把破页补好", "y")], "FOREST PLAY"),
        ("洞靠近起手区", "右上附近有破洞，后面还留着成片空位。你先怎么排？",
         [("从第一块完整的地方顺着排", "p"), ("先把最想留的格子放好，再补前面的页", "b")], "FOREST PANEL"),
        ("剩一个空位", "破页旁只剩一个空位，手上的小格勉强能挤进去。你会放吗？",
         [("就放进去，让这页按现有方案跑", "f"), ("把现有的格重排一次，试着腾出更整的地方", "p")], "FOREST STREET"),
    ]),
    ("手里这些格", "决定整手重拼或调整卡组", [
        ("手上多是长条", "抽上来的几格大多是长条，你会怎么处理？",
         [("先用手里现有的格拼到能跑", "p"), ("能重新抽取时，换一手试试", "i")], "STREET"),
        ("商店里改卡组", "路上进店，虚拟预算只够改一次。你怎么挑？",
         [("删掉这趟老是摆不进去的那格", "y"), ("买个没用过的新形状，试试搭配", "b")], "PLAY PANEL"),
        ("场上方案摆不顺", "点开始前发现前后两个格排反了。你怎么改？",
         [("移开其中一格，其他照旧", "f"), ("重新组合，把整张页顺一下", "b")], "STREET PANEL"),
    ]),
    ("还剩多少页", "在页数目标和练习之间安排一局", [
        ("五页目标", "商店街左上写着五页目标，已经用掉三页。你现在怎么摆？",
         [("复用已经跑顺的拼法，尽快收尾", "q"), ("多花一点时间，重排这轮不顺的格", "p")], "STREET PANEL"),
        ("普通纪录", "明的普通难度通关了，选择页记下了页数。你下一局怎么开？",
         [("还是用明，试着少花几页", "k"), ("如果洋子能选了，换她玩一遍", "r")], "SELECT PC"),
        ("一页给定格", "解谜模式只给一页和固定几格，初排没成功。你怎么重来？",
         [("留住这次放得顺的部分，只换一两格", "t"), ("清掉重排，从先读哪一格开始想", "p")], "PUZZLE PANEL"),
    ]),
    ("接下来的玩法", "按想练的东西或想看的内容选择本体路线", [
        ("明的菜单", "第一次进入角色页，只能选明。按开始前，你先看什么？",
         [("读完他那几行人物介绍", "s"), ("看看普通难度在哪，准备进场试一页", "q")], "SELECT"),
        ("两个角色都能用", "洋子已经解锁，下一趟你选谁？",
         [("选洋子，看看这次会拿到哪些漫画格", "b"), ("留在明身上，继续熟悉自己的排法", "t")], "SELECT PC"),
        ("有解谜可进", "空下来只想玩一小会儿，你进哪个模式？",
         [("进解谜，专心解一页", "p"), ("开普通，看这次能走到哪儿", "w")], "PC PUZZLE PLAY"),
    ]),
    ("短环节与声音画面", "选择即时观察、短难题或继续普通流程", [
        ("小游戏说明一页", "碰到短小游戏，说明页列出几个颜色的分档。你先做什么？",
         [("读清高一档差几题，再开始", "k"), ("看一眼规则就开始，边玩边记", "pace_flexible")], "SCORE"),
        ("已经达到一档", "小游戏已经拿到一个满意的档，你还想做什么？",
         [("进下一段，看看会不会拿到新格", "q"), ("留意这次分档，下次来试着再高一点", "k")], "PUZZLE SCORE"),
        ("一页动起来", "按下开始，黑白格变成商店街的像素动画。你目光先放哪儿？",
         [("顺着格子的触发来核对读序", "f"), ("就看明和街景一起动起来", "a")], "STREET PANEL"),
    ]),
    ("牌组成形后", "普通流程中对新格子和页面资源做取舍", [
        ("拿到新漫画格", "普通进度拿到一块新格，下页可以试。你怎么安排？",
         [("给新格留块空地，看看摆进页里是什么样", "b"), ("先把已经好用的几个格摆全", "f")], "PC PANEL"),
        ("胶带与补牌", "店里有修破页的胶带和可以加进组的格，这次只拿一样。你选什么？",
         [("先拿胶带，留个办法收拾破页", "y"), ("挑个新格，未来多一个拼法", "b")], "PLAY"),
        ("遇见分路", "普通流程走到分路，你怎么决定接下来的方向？",
         [("看看哪条能把已有的格改强", "g"), ("去还没见过的内容那边看看", "w")], "PLAY"),
    ]),
    ("页面活过来", "回顾漫画与像素之间的画面反馈", [
        ("黑白与霓虹", "回想商店街那一段，你更记得哪个画面？",
         [("黑白分镜在格子里慢慢拼成一页", "creative_edit_trial"), ("像素招牌和满街的颜色", "a")], "STREET"),
        ("林地的黑洞", "回想林地那张破页，什么比较难忘？",
         [("黑洞一出来，原先的排法只好改", "p"), ("纸面像是真的撕破了一样", "a")], "FOREST"),
        ("第一次看读序", "第一次看到格子按漫画读序动起来，哪里有意思？",
         [("每格能不能按预想的前后次序触发", "f"), ("像自己排了一页会动的漫画", "creative_edit_trial")], "PC PANEL"),
    ]),
    ("选人时记住了什么", "回顾人物原作识别与拼页差异", [
        ("明的选人页", "明的角色选择页，你现在还记得什么？",
         [("明的黑白立绘，像直接从原作里出来", "a"), ("普通难度下面那行最佳页数纪录", "k")], "SELECT"),
        ("改玩另一个人", "用过洋子或铃木以后，哪一点最能区分他们？",
         [("想起人物性格和外形", "r"), ("想起手里哪些格摆起来和平时不同", "b")], "SELECT PANEL PC"),
        ("只用明也记得", "就算只玩过明，现在想起他，你先想起什么？",
         [("菜单文字里写的那条一年期限", "s"), ("他跑进商店街时的像素造型", "a")], "SELECT STREET"),
    ]),
    ("再来一局的理由", "回顾页数、目标突破或可用格变化", [
        ("已经通关的页数", "普通通关之后，最可能让你再开一局的是什么？",
         [("我想看看能不能把用页纪录改小", "k"), ("我想换一批格，拼点没玩过的东西", "b")], "SELECT PLAY"),
        ("一页终于拼好", "解谜卡过一阵，后来总算把这一页排好。你最满意哪里？",
         [("揪出到底是哪两个格顺序弄反了", "p"), ("不看提示也能一次把整页跑完", "t")], "PUZZLE PANEL"),
        ("破页还能走下去", "那一回有好几格坏了，你还是把页跑完了。最想记住什么？",
         [("用小格绕过缺口的办法", "p"), ("可以继续下一张页，进度没断", "q")], "FOREST PANEL"),
    ]),
    ("普通局之外的印象", "回顾虚构人物对白、插图和短挑战节奏", [
        ("两个人坐在柜台", "回想洋子和河合在柜台那段，你先想起什么？",
         [("河合说话的样子和洋子的反应", "s"), ("暖色柜台和两个人的像素表情", "a")], "CHAT"),
        ("小游戏那张说明", "回想小游戏说明页，哪一处容易留下印象？",
         [("从低到高盖在左边的分档印章", "k"), ("中间放出来的那一格黑白原作", "c")], "SCORE"),
        ("一页之外还有什么", "回想一段普通流程，哪一点让你想接着玩？",
         [("前面还有没见过的插曲和小游戏", "s"), ("以为塞不下的格，后来总能想出别的摆法", "p")], "PC PANEL PLAY"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'FMANGAS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'FMANGA_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只看玩家如何做版面取舍、选择游玩节奏并理解画面或对白。无现实行为指引，个别小游戏只问画面与评分。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="fablemangasteam", title="杀手寓言 Manga Build Roguelike", game_ids=["steam-3187880"],
    scope="MONO ENTERTAINMENT 和讲谈社正式发行的 Steam App 3187880 Windows 简体中文版单机本体。按漫画格、普通难度、已经解锁的解谜或角色内容作答。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 发行时间显示 2025 年 11 月 5 日，讲谈社日本日历显示 11 月 6 日；为同一次发行及相同 App，与试玩 3969600 分开。",
        "人物用正式简中称呼。普通难度、明与每局核心分镜有成套替换；专家、洋子、铃木和解谜只在已经体验后提及。",
    ],
    modes=[dict(id='default', label="杀手寓言 Manga Build Roguelike · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
