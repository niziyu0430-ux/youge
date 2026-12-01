from question_authoring import SIGNALS, pack


PREFIX = "SINCE472"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中《星穹之下 数字版》", "https://store.steampowered.com/app/2838360/SINce_Memories_Off_The_Starry_Sky/?l=schinese", "official_store", "准确中文名称、Steam 2024-10-23、Windows、五人故事与旧宅。", "PQube 独立 Steam 本体"),
    reference("STORY", "MAGES 官方中文故事介绍", "https://memoriesoff.jp/since/cn/story/", "official_documentation", "大学生水元隼也、水元堂、哥哥鹰也、千飒的北条家旧宅改造委托。", "用于共同的开头"),
    reference("CAST", "MAGES 官方中文角色阵容", "https://memoriesoff.jp/since/cn/", "official_documentation", "千飒、伊势阳诗、黄春玉、大山优梨子、里美英和蓝乃等名字。", "共同故事人物"),
    reference("MUSIC", "MAGES 官方配乐与人物歌曲页", "https://memoriesoff.jp/since/cn/music/", "official_documentation", "阿保刚、角色主题和各自曲目。", "正式游戏的音乐"),
    reference("REL", "PQube Steam 发售公告", "https://pqube.co.uk/news/since-memories-off-the-starry-sky-is-out-now/", "official_documentation", "Windows 正式发行，中文版与五角色路线。", "与日版旧发行和主机版区分"),
    reference("DEPOT", "Steam Windows 公共分发信息", "https://steamdb.info/app/2838360/depots/", "community_reference", "正式分支 15963712。", "用于公版分发证据"),
    reference("EN", "PC 实玩全结局记录", "https://www.kirikiribasara.com/2024/10/23/since-memories-off-the-starry-sky-route-guide/", "firsthand_gameplay", "共通逐章、五路线分支、已读图标、两种跳过、锁存档、图鉴/音乐/结局列表，唱片和阁楼。", "与 Steam 版同行，取正常生活与人物对话"),
    reference("CN", "Steam 简中实玩线路校对", "https://steamcommunity.com/sharedfiles/filedetails/?id=3478368778&l=schinese", "firsthand_gameplay", "共通篇和五位主线角色、一至十一章真实选项、春玉和优梨子对话、阳诗的选择、千飒和英的结尾分叉。", "只用给定简中的安全普通选项，不以记录中的推荐为正确答案"),
        reference("HINATA", "官方中文伊势阳诗页", "https://memoriesoff.jp/since/cn/character/ise_hinata/", "official_documentation", "阳诗与北条家及童年玩伴关系。", "同一故事的角色说明"),
    reference("AZUSA", "官方中文里美英页", "https://memoriesoff.jp/since/cn/character/satomi_azusa/", "official_documentation", "英的官方简中名字和她在故事中的初遇。", "同一 Steam 角色故事"),
]


SLOTS = [
    ("共通篇先跟谁走", "从第一个方向和后续实际角色分叉选择。", [
        ("第三章走到千飒和春玉的分岔。你先选哪边？", "CN EN STORY",
         [("选千飒，想把北条家这条线看下去", "s"), ("选春玉，想知道她的新委托", "w")]),
        ("千飒线中又分出阳诗。你这次想先看谁？", "CN EN HINATA",
         [("继续千飒，看旧宅的事怎么收尾", "q"), ("转到阳诗，想知道她怎么想", "o")]),
        ("到了春玉和优梨子的分岔，你先往哪边读？", "CN EN CAST",
         [("跟春玉，想看她怎么做音乐", "a"), ("跟优梨子，想看她怎么选自己的路", "s")]),
    ]),
    ("第一次做旧宅的事", "先安排实际阅读，或选确在屏幕上的回应。", [
        ("千飒把旧宅改造交给隼也。他头一回接大活，你先留意什么？", "STORY STORE",
         [("先弄清委托里具体要改什么", "p"), ("先看这件事怎样让两人重新熟起来", "o")]),
        ("第二章聊到英可能来过水元堂。你会先做什么？", "CN EN AZUSA",
         [("顺着水元堂的线索往下猜", "p"), ("先看接下来她自己会怎么说", "s")]),
        ("第三章有机会再邀请对方进来。你会怎么读这段？", "CN EN",
         [("就点再邀请，听她怎么回答", "o"), ("先留档，想到她不答应该怎么办", "y")]),
    ]),
    ("说话要不要绕", "不同路线中公开可读、可独立回答的对话选择。", [
        ("美术馆那段，春玉的话一出口就让气氛尴尬。你会怎么接？", "CN EN",
         [("先为自己插话道歉", "o"), ("直说春玉这样讲话不合适", "r")]),
        ("阳诗犹豫时，你会让她自己决定，还是陪她再想想？", "CN EN HINATA",
         [("告诉她这是她自己该做的决定", "r"), ("还是一起慢慢考虑", "o")]),
        ("读到第三章问爷爷的提议，你会怎样往下读？", "CN EN STORY",
         [("停一下，梳理旧宅这条线还缺谁的说法", "p"), ("跟着隼也先把这一段往下读完", "s")]),
    ]),
    ("先听清还是往下走", "用实际已读跳过和首读场景的阅读方式。", [
        ("重读北条家刚交来旧宅委托的那段。看到已读提示，你会？", "STORY EN",
         [("用普通跳过，把时间留给新内容", "q"), ("重新看她把委托交给隼也时怎么说", "o")]),
        ("共通篇再遇到英，你想怎么接着读？", "CN EN AZUSA",
         [("从前面的照面重读，找熟悉感从哪来", "p"), ("按已读跳过，接着找第一次没看过的", "w")]),
        ("开始跳过熟悉的文字，却进了一段没看过的店里对话。你倾向？", "STORY EN",
         [("到没读过的地方就停下来看", "s"), ("这次想直接去检查后面的另一条线", "q")]),
    ]),
    ("把话和事分开", "保留普通生活的真实抉择，与开篇阅读并列。", [
        ("刚读到隼也在水元堂帮忙。此时你先留意哪边？", "STORY STORE",
         [("看他在店里和其他人说话的样子", "o"), ("看他的想法怎么又回到哥哥身上", "s")]),
        ("春玉和优梨子的共通线里，你看到争执。你会做哪件事？", "CN EN",
         [("上前说话，试着劝两边", "o"), ("先静观，听两个人怎么把话说完", "p")]),
        ("优梨子线说到怎么支持她。你更愿意选哪句话？", "CN EN CAST",
         [("支持她作为歌手继续成长", "g"), ("在她身边，做她有事能找的人", "o")]),
    ]),
    ("怎么存和重读", "在实际分岔和锁存档功能中用不同节奏。", [
        ("第一次选千飒或春玉前。你会把这个进度锁起来吗？", "EN CN",
         [("存一份并锁住，以后能从这分开读", "y"), ("这轮先顺着选，之后再考虑别的线", "r")]),
        ("打出春玉的一个结局了，你还想看另一个。先做什么？", "CN EN",
         [("回结尾前的存档，改最后那次回应", "i"), ("先放一下，接着读另一位角色的故事", "w")]),
        ("阳诗线里有留档等着用。你先看这一轮结尾，还是先读另一选法？", "CN EN",
         [("先把这一轮读完，不急着换", "q"), ("回存档看看另一种选择接到哪", "p")]),
    ]),
    ("在最后一句做什么", "实际无露骨的动作与同一人物早期的可替换选择。", [
        ("共通篇明明认识很久，剧情又要去找千飒。你更想先看什么？", "STORY CN EN",
         [("先去看这位老朋友现在的处境", "o"), ("看隼也自己的旁白，再点下一页", "r")]),
        ("千飒伸手，你能把手搭过去，也能看着她。你选哪边？", "CN EN",
         [("把手搭上去，让她知道自己在", "o"), ("先看着她，给这瞬间多点时间", "r")]),
        ("快到英的结尾，可以碰下她后背或安静地看着。你会？", "CN EN AZUSA",
         [("轻轻搭手，表示愿意陪着她", "o"), ("默默看着，让她照自己的节奏来", "h")]),
    ]),
    ("看什么记录", "正式本体中可随剧情查看或完成的内容。", [
        ("第一次看到水元堂之外的场景插图。你这时会先？", "STORY STORE CN",
         [("慢一点，看看画里藏了什么", "a"), ("继续读台词，弄清人是怎么到这的", "s")]),
        ("读完一条线，菜单有已收录的画面和音乐。你先开哪个？", "EN MUSIC",
         [("打开相簿，看留下了哪些场景", "c"), ("去音乐页，找刚在结尾听到的", "a")]),
        ("打开结局一览后，看见有些还没读到。你怎么安排？", "EN CN",
         [("趁记得选项，返回重要的分岔", "y"), ("先挑没读过的人物主线走一回", "w")]),
    ]),
    ("早期的旧宅与等待", "回忆共通篇里实际出现的人际和环境。", [
        ("回想千飒带来旧宅委托，你当时哪点印象更深？", "STORY STORE",
         [("重接儿时朋友的请求，让我想多读", "o"), ("原本只是家里的活，忽然成了大项目", "g")]),
        ("对水元堂的最初印象，你更记得什么？", "STORY CAST",
         [("隼也一边上大学一边回来帮忙", "h"), ("他在这里做事，却老想到哥哥", "s")]),
        ("改造旧宅一路读过来，你更愿意记住哪一面？", "STORY STORE",
         [("这栋房子慢慢带出过去的事", "p"), ("同伴从各有意见变成能商量", "o")]),
    ]),
    ("真实人物留下的印象", "围绕不同路线上最易回忆的角色行为。", [
        ("回看千飒和隼也一起做委托，你更记得什么？", "STORY CAST",
         [("两个人熟归熟，谈起正事还是会犹豫", "o"), ("会为了旧宅的事继续往前想办法", "q")]),
        ("听过春玉线那个唱片片段后，你更记得什么？", "CN EN MUSIC",
         [("找到旧唱片后听见的声音", "a"), ("看到人物因音乐一起说起从前", "s")]),
        ("如果读过优梨子坚持唱歌的那段，你最想想起哪边？", "CN EN CAST",
         [("她决定继续唱时的心情", "r"), ("别人怎么做才真的给了她支持", "o")]),
    ]),
    ("有变化的再读", "看同一路线不同回答、阅读标记与新画面的回顾。", [
        ("第一次碰到已读图标后，你更喜欢哪种重读？", "EN CN",
         [("按跳过，尽快到没看过的一页", "q"), ("留着共通段，重新体会熟悉的台词", "s")]),
        ("读过两个版本的同一个人物结尾，最难忘的是？", "EN CN",
         [("前面的选择原来会改变这一句", "p"), ("两边都有不同的人物心情能懂", "s")]),
        ("看到相簿里多出第一次读到的插图时，你更看重哪点？", "CN EN",
         [("能留住这一幕，下次回去找它", "c"), ("能再看一遍当时没注意的画面", "a")]),
    ]),
    ("读过之后还会想什么", "保留前期好奇和具体后期画面两种来源。", [
        ("开篇少女和隼也突然说完就走。你当时最想追哪条线？", "STORY STORE",
         [("她为什么这么说、到底认识谁", "p"), ("隼也听过之后要怎么过下去", "r")]),
        ("英线找到星空房时，你更容易记得哪件事？", "EN CN AZUSA",
         [("房间出现的画面", "a"), ("旧宅留下的事情终于接起来了", "p")]),
        ("再打开音乐页，哪种东西更让你想起当时的人？", "MUSIC EN STORE",
         [("听过某个角色那首歌后记住的调子", "a"), ("第一次在她的结尾听清那段唱词", "s")]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': "单独的《星穹之下》Steam 版。使用水元堂、北条旧宅、路线选择、存读档、已读跳过、作品内图鉴与音乐、五条人物故事。仅普通对话和叙事，不使用《告别回忆》其它作品。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.since-memories-off-the-starry-sky", "SINce Memories 星穹之下 数字版", ["steam-2838360"],
    "MAGES. Inc. 开发、PQube 发行的《SINce Memories 星穹之下 数字版》，2024-10-23 Steam Windows 正式版，公版 15963712，简中文本。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("题目把取舍写成玩家真正能选的路线、台词或阅读操作，不将固定情节写成能自由改造旧宅的玩法。",
           "用 Steam 简中或官方中文优先，分支间错过的题位有共通篇或其它路径可换。",),
)]
