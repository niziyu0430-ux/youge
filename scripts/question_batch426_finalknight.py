from question_authoring import SIGNALS, pack


PREFIX = "FINALKNIGHT"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam｜地下城骑士团 PC 本体", "https://store.steampowered.com/app/2072980/?l=schinese", "official_store", "Windows、简繁中、开发发行、抢先体验、单人九职业选四与团队构筑。", "App 2072980"),
    reference("DEV", "2oclocksoft｜Final Knight 产品介绍", "https://sites.google.com/view/finalknight/", "official_documentation", "四人、职业分类、材料、不同职业的成长和队伍属性。", "当前可用入口以 Steam 公告校正"),
    reference("UP", "2oclocksoft｜Steam 中文正式更新", "https://steamcommunity.com/app/2072980/allnews/?l=schinese", "official_documentation", "v0.85 菜单、v0.83 不同关卡商店、v0.82 同伴和概率、街机铁匠与套装、显示选项。", "仅共同当前系统；见该应用对应更新条目"),
    reference("ARCADE", "2oclocksoft｜街机模式更新原文", "https://steamdb.info/patchnotes/20177361/", "official_documentation", "街机商品、局内币及角色成长；源为厂商公告，SteamDB 镜像。", "已发布的街机单人玩法"),
    reference("CODEX", "2oclocksoft｜题材图鉴、职业和检索更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1799817379531303", "official_documentation", "职业、怪物、专长图鉴与独立奖励。", "Steam 新闻供稿与后续中文版本交叉核对"),
    reference("CAMP", "2oclocksoft｜营地铁匠合成", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1797185861805271", "official_documentation", "经典模式的营地铁匠，两件装备合成保留主件外观、会消耗副件。", "经典规则，非街机消耗定价"),
    reference("SUMMARY", "2oclocksoft｜职业与特性官方四月更新总结", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1798454487589237", "official_documentation", "转职、羁绊、特性检索／收藏、装备融合已公开。", "只用已经发布的条目"),
    reference("BUILD", "SteamDB｜2072980 Windows public", "https://steamdb.info/app/2072980/depots/", "community_reference", "Windows 公共分支 23064281。", "核已发行公开抢先体验版本"),
]


SLOTS = [
    ("先组一支四人小队", "基础职业和营地换人各是不同真实开局。", [
        ("九种基础职业里挑四个，你先从哪类开始？", "STORE DEV",
         [("先找能照顾全队的那一位", "b"), ("先挑自己一直想玩的职业", "r")]),
        ("才进队伍页，主控职业还没挑好。你会怎么定？", "STORE DEV",
         [("拿平常操作顺手的那个", "t"), ("换个没试过的职业，看它怎么成长", "i")]),
        ("营地能换队员。你想先换掉不习惯的人，还是维持当前小队？", "STORE SUMMARY",
         [("换个人，看看和其他队员合不合", "i"), ("先保持四人不动，多玩一轮", "g")]),
    ]),
    ("从第一轮的钱开始", "默认取街机第 1 关后的同伴商店，补普通开局和角色描述。", [
        ("街机第一关后开同伴商店，钱只够挑一位。你先看哪边？", "UP ARCADE",
         [("找适合眼下小队的一位", "b"), ("先留钱等下一家店", "y")]),
        ("招募面板写了角色定位和特性。你先看什么？", "UP",
         [("先看会不会填上我队里的空缺", "b"), ("先看面前这位有哪些少见的特性", "i")]),
        ("刚打开街机模式。你会先看完它的说明，还是直接开始一轮？", "ARCADE UP",
         [("先看看这模式保留哪些东西", "y"), ("直接玩一次，看看过程怎么走", "w")]),
    ]),
    ("技能和装备店", "第二关、商人概率和装备详情均用已宣布本体。", [
        ("街机第二关后的技能商店开了。你会把钱花在哪项？", "UP",
         [("先买最适合手头小队的一项", "b"), ("先留一点，看下一家卖什么", "y")]),
        ("商人页面会显示物品出现概率。你会先看它吗？", "UP",
         [("先看看，下次补货好有个数", "p"), ("就看这一次实际出了什么", "f")]),
        ("新版拿到装备会弹出详情。你会马上比，还是先放包里？", "UP",
         [("先对照目前在用的属性", "b"), ("先收着，等到了店再一起整理", "y")]),
    ]),
    ("营地两件装备", "经典营地合成、街机铁匠及基础套装筛选切开。", [
        ("经典模式铁匠合成会消耗第二件。你手上两件都还合用，会怎么选？", "CAMP SUMMARY",
         [("合成，保留更喜欢的那件外观", "a"), ("先分给两位队员，各用一件", "b")]),
        ("街机第三关后碰到能合成的商店。你会当场试吗？", "UP ARCADE",
         [("试一项一直想留的特性", "b"), ("先看接下来还要买什么，再决定", "y")]),
        ("手上有一件新套装部件，现有搭配也够用。你怎么安排？", "UP STORE",
         [("先收起来，看看能否凑成一套", "c"), ("先试穿一局，比较自己的读数", "f")]),
    ]),
    ("图鉴先翻哪页", "图鉴、普通出场角色和专长收藏互换。", [
        ("打开角色图鉴，你更想先看哪项？", "CODEX",
         [("没用过的进阶职业", "w"), ("常带的职业还能怎么成长", "g")]),
        ("进图鉴时刚碰过一只新怪。你会先查哪里？", "CODEX",
         [("翻它那一栏，看看这回记下什么", "p"), ("去翻角色页，看看换队时能试什么", "i")]),
        ("特性一览能收藏感兴趣的条目，你通常怎么留？", "SUMMARY CODEX",
         [("先收藏当前搭配正在缺的", "b"), ("把这回首次看见的也标下来", "c")]),
    ]),
    ("把显示调到顺手", "用途是版面设置和反馈，不涉及现实攻击。", [
        ("角色短语音有频率设置。带四人时你会调成什么样？", "UP",
         [("多留一些，听出大家各自的声音", "r"), ("减到偶尔出现，方便看界面", "y")]),
        ("同屏特效有点多。你会调小效果，还是保留原画面？", "UP",
         [("先调小一点，让像素人物更好认", "f"), ("原样，想留住完整的演出", "a")]),
        ("回营地开菜单，你会先看队伍，还是先整理新装备？", "UP STORE",
         [("先对一下四个人的职业和装备", "b"), ("先看刚拿到哪些物件", "c")]),
    ]),
    ("进阶解开前后", "高级职业只在确认有选择时问，普通职业与营地都能早答。", [
        ("进阶职业页出现可选分支，你会怎样挑？", "SUMMARY UP",
         [("先看能不能补现在队伍的缺口", "b"), ("试一个过去没见过的分支", "i")]),
        ("街机角色已经选好，普通职业还有选择。你想沿用同一套吗？", "ARCADE UP",
         [("沿用熟职业，先体会新角色差在哪儿", "t"), ("换开局思路，看看能搭出什么", "i")]),
        ("常用的队员升了一级，你会先瞄一眼哪页？", "DEV SUMMARY",
         [("看成长和转职还缺什么", "g"), ("看手上的装备有没有适合调整的", "b")]),
    ]),
    ("第二轮开的时候", "基础队伍、首次商店结算和街机切换是不同入口。", [
        ("重开街机，你是先换开局的人，还是先沿用这一位？", "ARCADE UP",
         [("换个没见过特性的人", "i"), ("继续这一位，多试几种可买的东西", "t")]),
        ("第一趟结算后拿到钱和素材。你会先做哪件事？", "STORE DEV",
         [("整理装备要用的材料", "c"), ("按已有队伍去看下一回要花多少", "y")]),
        ("队伍有空位，后面还能重新招人。你会现在填上吗？", "STORE UP",
         [("先招一个眼下合适的角色", "b"), ("把钱留着，等遇上更想要的那位", "y")]),
    ]),
    ("第一次组四人的记忆", "早期四人与独立职业和像素观感。", [
        ("第一次把四人凑齐，最让你想马上开一段的是什么？", "STORE DEV",
         [("各人的职业放在一起刚好", "b"), ("喜欢的像素角色终于同队", "r")]),
        ("最早那几种职业，你后来特别记得哪一种体验？", "STORE DEV",
         [("有一位操作起来特别舒服", "t"), ("换职业就能看出团队分工变化", "b")]),
        ("看了队伍界面的一排像素小人，你后面更记下了什么？", "UP DEV",
         [("不同人的衣服、表情和颜色", "a"), ("只看图标就认出谁负责什么", "f")]),
    ]),
    ("把旧装备放到哪里", "可回顾第一次掉落、营地合成或套装，不要求后段。", [
        ("第一次把两件装备交给铁匠，你后来记得什么？", "CAMP SUMMARY",
         [("原本舍不得换的外观能保住", "a"), ("两种特性终于能在一件上出现", "b")]),
        ("拿到第一件新装备，哪个地方最让你愿意接着收？", "UP STORE",
         [("详情把属性变化说得明白", "f"), ("以后还能碰到同套的其他部件", "c")]),
        ("换过一轮套装后，什么让你想再去搭一套？", "UP",
         [("用不同组合能看出队伍性能变化", "b"), ("慢慢找齐同一套的各部分", "c")]),
    ]),
    ("留在什么界面比较久", "图鉴、第一次技能店与读取设定都是真实玩法。", [
        ("回想特性图鉴，你最喜欢补全哪一类？", "CODEX SUMMARY",
         [("现在队里真的有人用到的", "b"), ("开过几轮才慢慢碰见的新条目", "c")]),
        ("第一次在街机逛完技能店，你更想保留什么经验？", "UP ARCADE",
         [("想好什么时候花，后面还有别种商店", "y"), ("记下哪种新东西让我想换玩法", "i")]),
        ("调过短语音或特效以后，你更愿意长期保留哪种设置？", "UP",
         [("第一次开时那种完整的像素演出", "a"), ("让人和提示更容易分辨的画面", "f")]),
    ]),
    ("什么时候想开下一轮", "核心经典前段、街机独立局和进阶成长均能作答。", [
        ("下一回还想开一轮《地下城骑士团》，最想试什么？", "STORE DEV",
         [("换两个人，看看小队变成什么样", "i"), ("把平常用的那位再练得更顺", "t")]),
        ("继续街机前，你更想带着哪个目标开局？", "ARCADE UP",
         [("把第一个同伴店的几种选法多试试", "i"), ("看看能不能遇到之前缺的东西", "c")]),
        ("如果回营地再看一眼，哪边会留你更久？", "CAMP CODEX DEV",
         [("铁匠那儿还有一堆装备可以比较", "b"), ("职业图鉴里还有几个没弄明白", "p")]),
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
            'interpretation_boundary': "限已经实装的单人本体、四人奇幻职业、营地、街机结算与商店、图鉴和设置。每槽可从基础玩法或早期版本中找替换。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.final-knight", "地下城骑士团", ["steam-2072980"],
    "Steam Windows App 2072980，2oclocksoft／GRAVITY《地下城骑士团》公开抢先体验本体 v0.85，public Build 23064281。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 于 2025-01-12 显示抢先体验上架，Windows 原生，简体和繁体中文界面。当前公开本体为 2026-05-03 v0.85。",
           "另有免费 Prologue App 3164240；题目不依赖序章、局域网、同屏朋友或计划中的 1.0。",
           "只采用正式售出的 EA 本体确有的菜单、装备倾向与结算，不假定每个商店都有同一种选项。",),
)]
