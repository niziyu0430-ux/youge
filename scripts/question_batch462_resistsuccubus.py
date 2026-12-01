"""《抵抗魅魔》2024 Windows 正篇专属题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("SCBCITY_STORE", "Steam 简中已发行的 Windows 主游戏",
           "https://store.steampowered.com/app/1868000/?l=schinese",
           "official_store", "赛琳、贝丝、伙伴去留、城镇经济、倒计时、虚构招募、技能卡组、无双、设置可切换新旧美术"),
    source("SCBCITY_HELP", "Steam 简中本体平台及发行记录",
           "https://help.steampowered.com/zh-cn/wizard/HelpWithGameTechnicalIssue?appid=1868000",
           "official_product", "原生 Windows 同产品，2022 先行公开与正式发行身份"),
    source("SCBCITY_UI", "开发者已发城内显示与独白公告",
           "https://steamcommunity.com/games/1868000/announcements/detail/4607833411884673554?l=english",
           "official_documentation", "普通城市建筑显示、城中角色独白、状态动画、建筑技能提示，只取本体界面"),
    source("SCBCITY_ABYSS", "开发者已发布梦魇深渊调整",
           "https://steamcommunity.com/games/1868000/announcements/detail/4372516526000389179?l=english",
           "official_documentation", "梦魇深渊的层数与不同长度的天数安排，成长节奏"),
    source("SCBCITY_RELEASE", "官方已发本体的短公告",
           "https://steamcommunity.com/games/1868000/announcements/detail/3390665221823764326?l=english",
           "official_release", "同一 App 已开放游玩"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("story", "赛琳与贝丝的正篇线索", (
        ("贝丝出现后，城里开始倒计时。你先想弄清什么？",
         "她为什么偏偏找上赛琳|城里的人眼下要面对什么", "p s", "SCBCITY_STORE"),
        ("赛琳以前带过联盟，这次还得照看城里的事。你先留意哪边？",
         "她怎样权衡城主的责任|她以前怎么走到这个位置", "r s", "SCBCITY_STORE"),
        ("剧情忽然跳到城池倒计时。你怎么接着玩？",
         "先看赛琳身边的人怎么回应|先去城镇页看看要办哪些事", "o y", "SCBCITY_STORE SCBCITY_UI"),
    )),
    ("city", "城镇经济和新 UI", (
        ("城里金币不多，建筑和队员都等着安排。你先处理哪件？",
         "先看城里的日常收支|留钱给下次招募", "y g", "SCBCITY_STORE SCBCITY_UI"),
        ("城市显示更新后，建筑图标比以前醒目。你会先打开哪里？",
         "点熟悉建筑，看新的说明怎么摆|先浏览所有建筑，看看哪一个之前没留意", "f w", "SCBCITY_UI SCBCITY_STORE"),
        ("回到城里，既能接着看剧情，也能整理经营。你先做什么？",
         "接赛琳刚停下的那段故事|把城池待办和金币安排理清", "s y", "SCBCITY_STORE SCBCITY_UI"),
    )),
    ("recruit", "实际伙伴招募、人类精灵等队伍选择", (
        ("新的精灵伙伴出现在招募页，你队里已经有熟悉的人类伙伴。你怎么选？",
         "试着加入新伙伴，看看互动怎样变|继续用熟悉队员，把他们养下去", "i g", "SCBCITY_STORE"),
        ("想换一位伙伴，翻到法师和兽人都在列表。你先看什么？",
         "看谁能填队里缺的一类角色|先看看哪一位的设定更吸引自己", "b r", "SCBCITY_STORE"),
        ("招募回来一位新人，你会先处理什么？",
         "把技能卡和旧队员一起过一遍|先留意他和赛琳碰面后说了什么", "b o", "SCBCITY_STORE"),
    )),
    ("deck", "技能卡的游戏内构筑", (
        ("拿到一张新的技能卡，手里已有用顺的组合。你怎么试？",
         "把新卡单独换进去，看看差别|先把旧组合继续用完整一段", "b t", "SCBCITY_STORE"),
        ("技能卡越来越多，想给一位新伙伴配一套。你先做什么？",
         "先定想尝试的风格，再挑卡|翻一遍没用过的卡，从它们里找主意", "y i", "SCBCITY_STORE"),
        ("城镇已经理完，还有空改技能卡。你打算怎么做？",
         "只调整刚觉得别扭的一张|重新配一组，试试不同组合", "f b", "SCBCITY_STORE"),
    )),
    ("decision", "普通角色与去留的真实选择", (
        ("有个选项可能让伙伴离开。你更想先想清什么？",
         "赛琳会怎么对这个人说|队伍少了这个伙伴还缺什么", "r y", "SCBCITY_STORE"),
        ("伙伴的反应和想的不同，城里也有别的事要做。你先处理哪边？",
         "继续看看这件事会怎样影响他们|回到城镇的发展，过会儿再读", "s y", "SCBCITY_STORE"),
        ("剧情看到了关于一位伙伴的新消息，你会在哪放慢？",
         "看他为什么会跟赛琳一起走|看这次选择以后队伍有哪些变化", "o f", "SCBCITY_STORE"),
    )),
    ("mode", "本体的模式选择和已发行梦魇层", (
        ("想回看赛琳的主线，菜单上有无双模式。你会怎么选？",
         "进无双，集中看剧情|留在常规流程，接着经营城池", "s y", "SCBCITY_STORE"),
        ("玩过常规篇以后，看到梦魇深渊能选层。你会怎么开？",
         "选较熟的一层熟悉成长节奏|挑没试过的一层，看要过多少天", "t w", "SCBCITY_ABYSS"),
        ("这次只剩短时间开游戏。你最想玩哪种？",
         "直接读一段无双里的主线剧情|开常规档，处理一轮城镇和招募", "s y", "SCBCITY_STORE"),
    )),
    ("day", "按可见日程作取舍", (
        ("城里的倒计时短了一天，手头还有金币和卡牌要看。你先去哪？",
         "进经济页，先想后面几天怎么过|进卡牌页，把已有卡理舒服", "y b", "SCBCITY_STORE"),
        ("新开层后看到深渊天数和之前不同。你怎么排这一局？",
         "把时间分给几个阶段，先定阶段目标|先照平时玩，到时再看新节奏", "y i", "SCBCITY_ABYSS"),
        ("一天快过完，城里还能开一项安排。你先做什么？",
         "留一会看看伙伴的故事|把城镇要用的金币留好", "o y", "SCBCITY_STORE SCBCITY_UI"),
    )),
    ("settings", "正式公布的美术开关与城内语音", (
        ("设置里能切换新旧美术。你拿什么判断要留哪套？",
         "看自己熟悉的城镇建筑哪套更好看|看常点的面板哪套更清楚", "a f", "SCBCITY_STORE SCBCITY_UI"),
        ("在城市页听见赛琳的新增独白，你会怎么做？",
         "留一会，把这句听完|按之前计划先开建筑菜单", "o q", "SCBCITY_UI"),
        ("城里数值偏低时界面有新的动画。你会先留意什么？",
         "看提示在画面上的哪一处出现|去城镇页看看有哪些正在等安排", "f y", "SCBCITY_UI"),
    )),
    ("castmemo", "回顾主线人物而非成人剧情", (
        ("说到赛琳，哪一面最先留在记忆里？",
         "带着联盟经历回到城主身份|被倒计时推着走还要处理身边人的事", "r s", "SCBCITY_STORE"),
        ("复述本篇开端时，你先讲哪一句背景？",
         "有人忽然找上这位城主|过去带队的人现在得管起一座城", "s r", "SCBCITY_STORE"),
        ("回想故事里伙伴的去留，你更在意什么？",
         "当初哪句话让关系变了|看到后来谁还在队伍里", "p o", "SCBCITY_STORE"),
    )),
    ("townmemo", "回顾经营节奏、美术与图标", (
        ("玩下一段之前，哪种变化最能让你记住城池？",
         "安排几轮以后金币和建筑都有了进度|城镇上出现新的动态效果和语音", "g a", "SCBCITY_STORE SCBCITY_UI"),
        ("哪一件小事让你一开档就熟悉？",
         "先把城市建筑翻一遍的习惯|先听城里人物说上一句", "y o", "SCBCITY_UI SCBCITY_STORE"),
        ("和别人聊这作的城镇，你更想谈哪面？",
         "怎么把经营时间排得连贯|怎么看出新旧美术各自的风格", "y a", "SCBCITY_STORE SCBCITY_UI"),
    )),
    ("growmemo", "回忆招募和搭配", (
        ("回想养队伍时，你最愿意保留哪段经历？",
         "坚持养成一位最喜欢的伙伴|拿到新卡后试出了不一样的组合", "g b", "SCBCITY_STORE"),
        ("哪项变化让你最容易回想起当时那局？",
         "人类和精灵搭在一起的队页|换掉几张卡后熟悉起来的节奏", "b f", "SCBCITY_STORE"),
        ("想给重开留下一件经验，你先记住什么？",
         "哪类角色自己最愿意培养|哪种卡组自己还想再试", "g b", "SCBCITY_STORE"),
    )),
    ("returnmemo", "故事或常规新一轮", (
        ("下次想重开，你更想先做什么？",
         "走无双模式读还没看的剧情|重摆一次城镇与伙伴的安排", "s y", "SCBCITY_STORE"),
        ("想起自己接触过的模式，哪种更想花下一晚？",
         "再看一段赛琳的普通主线|在梦魇深渊试一个新的层数", "s k", "SCBCITY_STORE SCBCITY_ABYSS"),
        ("玩完一轮后最想和朋友说哪件事？",
         "哪位伙伴让自己想接着读|哪次经营安排终于跑顺了", "o g", "SCBCITY_STORE"),
    )),
]


PACKS = [pack(
    "resistsuccubus1868000", "抵抗魅魔", ["steam-1868000"],
    "正式本体发布于 2024 年 7 月，取已公开的普通城镇、无双及梦魇深渊规则。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("问游戏内菜单、城镇经济、虚构角色与正常剧情、卡牌配置和游戏显示设定，排除付费或附加内容，以及成人剧情细节。",),
)]
PACKS[0]['sources'] = SOURCES
