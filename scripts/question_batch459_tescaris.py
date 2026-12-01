from question_authoring import SIGNALS, pack


PREFIX = "TESCARIS"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 简中独立正式版与游戏说明", "https://store.steampowered.com/app/3201880?l=schinese", "official_store", "官方中文标题、卡牌生成与填盘、120 关、每日题、能力牌。", "Windows 正式本体"),
    reference("VIDEO", "开发者正式玩法录屏 Gameplay", "https://video.akamai.steamstatic.com/store_trailers/3201880/781677/f53f817dac86c375fb360f86becc9756e3896808/1750880411/hls_264_master.m3u8", "official_documentation", "01:33 实录，落子前预览、方向箭头延伸、浅紫格、深色区域阻隔、旋视角和变化、满盘动画。", "Steam Windows 官方公开玩法"),
    reference("CARDS", "开发者官方卡牌画面与棋盘", "https://store.steampowered.com/app/3201880/Tescaris____A_Soothing_Cute_Puzzle_Game/?l=schinese", "official_documentation", "各种方向牌、改变方向、双箭头、小丑图案卡、二维风格与斜角盘面。", "正式截图样例"),
    reference("FIRST", "Steam 实玩者对伸展和收回方块的描述", "https://store.steampowered.com/app/3201880/Tescaris____A_Soothing_Cute_Puzzle_Game/", "firsthand_gameplay", "拖放、旋转、长按收回、延伸抵边或到邻块、多同向箭头同时伸展。", "仅采用后来更新保留的游戏机制"),
    reference("FIRSTZH", "简中正式题实测能力卡与视角", "https://store.steampowered.com/app/3201880/_/?curator_clanid=35709504&l=schinese", "firsthand_gameplay", "可变视角、箭头延展、单方向牌、小丑复制、通关声画和不同解法。", "正式 PC 本体体验"),
    reference("UPDATE", "开发者正式放出 2–4 章", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6146943657173921375", "official_documentation", "四章已发布、提示开关、关卡选择、每日得分与画廊。", "正式 120 关免费内容"),
    reference("GALLERY", "开发者可存经典模式完成图的更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6212245217911885701", "official_documentation", "已装画廊、手动保存经典通关画面、每日完成图呈现。", "被保留的正式功能"),
    reference("DAILY", "开发者每日题正式上线与排行榜", "https://steamcommunity.com/app/3201880/allnews/", "official_documentation", "每日题、新形状、计分、排行榜、完成图和画廊。", "只用于实际做过的历史或当前可参与的盘面"),
    reference("ACH", "Steam 官方简中 32 成就", "https://steamcommunity.com/achievements/3201880?l=schinese", "official_documentation", "章节五关里程碑、四章、一次/三次/五次每日完成。", "Windows 本体同编号"),
    reference("BUILD", "Steam Windows 默认公开构建", "https://steamdb.info/app/3201880/depots/", "community_reference", "公开构建 17558705，2025-03-01 更新。", "原版单机分发"),
]


SLOTS = [
    ("放第一张牌", "早期空盘、L 形预览和普通直条均不同。", [
        ("空棋盘刚出来，你第一张从哪儿放？", "VIDEO STORE",
         [("从角上起，先把一条边理顺", "y"), ("从中间试，看看两边能留多大", "i")]),
        ("手里有 L 形牌，你想先怎样摆？", "VIDEO FIRST",
         [("转一下，让它贴住边上的空位", "p"), ("先放原方向，看看会伸到哪里", "f")]),
        ("手里还有一张直条，你会先用吗？", "CARDS FIRST",
         [("现在用，先占一列直的空位", "q"), ("留一留，等只剩细缝时再用", "y")]),
    ]),
    ("箭头能伸到哪", "只问已经看到棋盘上真实方向：边界、相邻块、双箭头。", [
        ("一张牌的箭头指向空列，你现在就铺吗？", "VIDEO FIRST",
         [("先铺，看看它能填到哪格", "f"), ("先数一数，给另一张牌留位置", "p")]),
        ("伸过去会顶到现有方块，你还放这里吗？", "FIRST VIDEO",
         [("放，想用旧块挡出想要的长度", "p"), ("换一个空处，留一条能铺长的", "i")]),
        ("卡上两个箭头同向，你先看什么？", "FIRST CARDS",
         [("看这两排伸到哪儿停", "p"), ("先看原来的小块能放进哪块空地", "t")]),
    ]),
    ("挡路与留缝", "三个不同深色隔块、浅色已占格及小缺口情境。", [
        ("中间那排深色块挡住了空格，你先填哪边？", "VIDEO CARDS",
         [("先补容易被隔出来的那片", "p"), ("从外边填起，给中间留办法", "y")]),
        ("浅紫格已经占着，旁边却有白格。你怎么铺？", "VIDEO",
         [("让方向箭头朝着白格延伸", "p"), ("先在盘面别处放一张看看", "i")]),
        ("剩下两格不连在一起，你先做什么？", "VIDEO FIRST",
         [("回头改前一块，让空位接起来", "p"), ("先看手里的方向牌能不能各补一格", "c")]),
    ]),
    ("能力牌怎么用", "主替都能凭本体普通或已实装技能答，图标动作有不同触发。", [
        ("只剩白格不好挤，手里还有普通牌。你先试哪步？", "VIDEO FIRST",
         [("转转剩下的牌，看能不能贴边", "t"), ("收回刚才那块，给最后一张腾位置", "p")]),
        ("单箭头能力牌在手里，你现在就改方向吗？", "FIRSTZH CARDS",
         [("现在改，让那块朝空格伸", "b"), ("先试普通牌，把它留在手里", "y")]),
        ("拿到小丑牌能复制方块，你会复制谁？", "FIRSTZH VIDEO",
         [("复制形状已经看熟的那块", "t"), ("复制能沿空边铺开的那块", "b")]),
    ]),
    ("摆错以后", "主折返长按，替代是全部重来或改视角复核。", [
        ("刚放的蓝块堵了一列，你先收回它吗？", "VIDEO FIRST",
         [("先收一块，尽量沿用前面的摆法", "f"), ("用右上角重开，从另一边起手", "i")]),
        ("准备点重开时，只剩角落差一格。你怎么选？", "VIDEO CARDS",
         [("继续修这一局，把最后空格补上", "t"), ("清掉重新排，试个不留缝的起手", "y")]),
        ("俯看已经填得差不多，你要换斜角确认吗？", "CARDS FIRSTZH",
         [("换，想从斜角看看各块的边", "a"), ("留正上方，逐格看看没填哪儿", "p")]),
    ]),
    ("提示与选关", "改选关、开提示和看章节，三个不同、确有入口。", [
        ("第一章卡了一会儿，你到设置开提示吗？", "UPDATE",
         [("开，看看是哪里想漏了", "f"), ("先关着，自己再试另一种摆法", "t")]),
        ("选关能回到已过的棋盘，你会怎么用？", "UPDATE ACH",
         [("找一张做过的，试一条新解法", "i"), ("接着点下一关，想看还会加什么", "q")]),
        ("下一章已经能进，你要先去吗？", "UPDATE ACH",
         [("进去，看看新章给什么牌", "w"), ("留下把前一章还没过的几关做完", "c")]),
    ]),
    ("通关以后", "早期经典残局、画廊和在线历史都独立。", [
        ("经典关刚填满，你下一个动作是什么？", "VIDEO GALLERY",
         [("留这张完成图，想以后翻到", "c"), ("开下一张，看看牌换了没有", "q")]),
        ("画廊里已存了几个解法，你先挑哪张看？", "GALLERY DAILY",
         [("挑颜色铺得最顺眼的", "a"), ("找最卡的那回，看看最后怎么摆的", "p")]),
        ("做过每日谜题的那天，你更愿意看什么？", "DAILY ACH",
         [("看看自己的得分是哪一档", "k"), ("看看今日这张做完留下的图", "c")]),
    ]),
    ("给自己设个小目标", "首章及普通模式可答，其他是已玩过的成绩任选。", [
        ("这盘还有几张牌没用，棋盘已快填好了。你会？", "FIRST VIDEO",
         [("能填满就过，剩下的不用", "q"), ("试试能不能省下更多牌", "k")]),
        ("首章凑满五关的标记亮了，你接着做哪项？", "ACH UPDATE",
         [("再做几关，把下一排也点亮", "g"), ("回一张老图，用新的摆法试试", "i")]),
        ("每日榜上有人分更高，你下回准备怎样玩？", "DAILY",
         [("还是试每日，想超过原来分数", "k"), ("回经典关，把新牌先用熟", "t")]),
    ]),
    ("棋盘的第一印象", "盘面、手势与立体轮廓对应本作画面。", [
        ("第一次摆那几块粉蓝软糖，你先注意到什么？", "VIDEO CARDS",
         [("并排变成一片颜色的样子", "a"), ("每块带的小箭头各有方向", "p")]),
        ("视角转到斜着看，你觉得哪里好认？", "CARDS FIRSTZH",
         [("彩块像真实叠起的一小盘糖", "a"), ("那些被前后块夹着的边缘", "p")]),
        ("放下方块时的小动效里，什么让你最顺手？", "VIDEO FIRSTZH",
         [("一放进去，会有一下轻轻的反馈", "f"), ("铺满时颜色和亮光一起动起来", "a")]),
    ]),
    ("脑子里留下的解法", "不同使用体验有基本形状、阻挡和特殊牌。", [
        ("第一次看箭头一路延展，你更喜欢哪点？", "VIDEO FIRST",
         [("原来一张小牌能铺过一整片", "p"), ("软糖多出来那几格的动效", "a")]),
        ("用旧块挡住延展之后，你记住了什么？", "FIRST VIDEO",
         [("小地方摆对，全盘的边也对了", "p"), ("下次可以用这招试另一种排法", "i")]),
        ("第一次用小丑牌把方块复制出来，你更在意什么？", "FIRSTZH CARDS",
         [("终于补齐原来缺的形状", "b"), ("意外拼成了和平时不同的一张", "i")]),
    ]),
    ("关卡怎么让人留下来", "五关普通或历史每日能答，留基础。", [
        ("第一章过了几关，你哪种满足感更强？", "ACH UPDATE",
         [("能明显感觉自己越摆越顺", "g"), ("碰到没见过的空位，慢慢猜出来", "p")]),
        ("开过提示以后，你更记得什么？", "UPDATE",
         [("终于知道哪块还值得想一下", "p"), ("下一次不看提示也能自己摆", "t")]),
        ("玩过几次每日题以后，是什么让你再来？", "DAILY ACH",
         [("想看不同的一盘会给哪些牌", "w"), ("想把做过的日题多攒一张", "c")]),
    ]),
    ("回头看自己的棋盘", "成品、反复解和画廊三类实际亲历。", [
        ("只看自己填好的第一盘，你最想看清哪里？", "VIDEO CARDS",
         [("最难塞进去的那几个小格", "p"), ("几种颜色刚好拼在一起的样子", "a")]),
        ("重做经典关得到另一解，你乐在什么地方？", "FIRST UPDATE",
         [("居然换个开头就能拼完", "i"), ("第二遍终于不用反复收回牌", "t")]),
        ("看见画廊按完成图排过来，你更喜欢什么？", "GALLERY DAILY",
         [("这是我一关关留下的记录", "c"), ("每盘都有不一样的颜色和排法", "a")]),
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
            'interpretation_boundary': "包含正式 120 关、游戏卡牌、立体棋盘、提示、选关、画廊和已经玩过的每日谜题。仅以本体正常机制为准。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.tescaris", "软糖方块", ["steam-3201880"],
    "YS246 Games 独立正式游戏《软糖方块 - 一款治愈系解谜游戏》，原名 Tescaris，Steam Windows 2024-09-24 正式版和默认公版 17558705。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 正式简中标题软糖方块 - 一款治愈系解谜游戏，简称软糖方块。3201880 是正式应用，3340360 为独立试玩。",
           "首发后更新支持普通关选关、提示及经典关完成图。较早的实玩评测只核对棋盘手势与延展，不拿其余当现版界面。",
           "历史每日题、成绩榜、章节后段和特殊牌只作为可替换经历，不承诺在线日历和榜单今天刷新。每槽有本体经典早期情境。",),
)]
