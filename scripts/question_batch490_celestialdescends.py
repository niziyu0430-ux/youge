"""天临混元 Steam 本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CELESTIAL_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《天临混元》简中本体与当前抢先体验说明",
           "https://store.steampowered.com/app/2765320/Celestial_Descends/?l=schinese",
           "已公开 Windows 单人版；仙侠故事的天命设定、四种难度、伙伴、符石法宝、炼制、御鲲、世界探索、钓鱼与金蝉树。",
           "不采用完整版计划所列结局、高阶内容；御鲲和开世界图按真实进入后作答。"),
    source("V18", "《天临混元》开发组 V0.1.8 简中公告",
           "https://www.taptap.cn/moment/863017935898150963?group_id=705137",
           "20 章《师尊》由紫炎心谷进入，霜凌离队；苍狼之溪幽珀，灵果藤、灵果页与佚事簿，UI 弹窗及新配音。",
           "只据明载的 v0.1.8 已发布机制；未经历更新或后段可换。"),
    source("V19", "Steam 官方新闻接口：开发组 Version Update V0.1.9",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=2765320&count=3&maxlength=0&feeds=steam_community_announcements",
           "公告 ID 1850460852988515 载于 2026-11-27：地界 21–22 章实装、第 5 章秋叶真人入队提示修复、退出战场确认、早期提示频率变动。",
           "后续天界未写入题；该来源英文原文，中文术语「秋叶真人」与 V0.1.8 交叉核对。"),
    source("FISH", "《天临混元》开发组 Steam 版本 V0.1.4",
           "https://store.steampowered.com/app/2765320/Celestial_Descends/?curator_clanid=45134494&l=tchinese",
           "开发者修复过苍狼之溪地图实际钓鱼点；可与商店的钓鱼功能相互核对。",
           "钓鱼按已体验作答，不列出钓率、配方或真实方法。"),
    source("STONE", "官方界面：石台回合盘面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2765320/1ae747120ff374b5d686a74121c74b0516315fa7/ss_1ae747120ff374b5d686a74121c74b0516315fa7.1920x1080.jpg?t=1795511137",
           "方格、回合数字、各角色图标、小地图及石台和屋脊的画面。",
           "Steam Windows 本体官方图；仅凭画面核可见项。"),
    source("GRID", "官方界面：林间的技能信息",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2765320/1165d55238417ff6a41916b8a9f0b67055007370/ss_1165d55238417ff6a41916b8a9f0b67055007370.1920x1080.jpg?t=1795511137",
           "树根包住的场景，可见回合数、地图和打开的技能详情，彩色格子。",
           "Steam Windows 本体官方图；仅凭画面核可见项。"),
    source("ALLY", "官方界面：角色属性页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2765320/9fca478131b1c9c06d9e58a5214ca012859adce6/ss_9fca478131b1c9c06d9e58a5214ca012859adce6.1920x1080.jpg?t=1795511137",
           "底下一排队友头像，属性数值、技能栏和角色模型，可切到培养与本命武器页。",
           "Steam Windows 本体官方图；仅凭画面核可见项。"),
    source("RELIC", "官方界面：本命武器页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2765320/2b9de2bfc5101d2ac4b39aab60635d7b1f7602ae/ss_2b9de2bfc5101d2ac4b39aab60635d7b1f7602ae.1920x1080.jpg?t=1795511137",
           "角色装备的蓝色虚构武器图样、升级入口、属性、符石条目和圆形槽位。",
           "Steam Windows 本体官方图；仅凭画面核可见项。"),
    source("PORTAL", "官方界面：落日灵门一带",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2765320/ad976e9c0e85c5ced44c54b88b611859f0a74037/ss_ad976e9c0e85c5ced44c54b88b611859f0a74037.1920x1080.jpg?t=1795511137",
           "暮色、奇岩、圆形发光物、地图上户外可见的角色与出发提示。",
           "Steam Windows 本体官方图；仅凭画面核可见项。"),
]


GROUPS = [
    ("第一次怎么看", "早期即能遇到的叙事、难度与回合信息", [
        ("天命外的人", "刚知道主角不在天命棋谱上，你更想先做什么？",
         [("顺着剧情找原因", "s"), ("去试试这人玩起来怎样", "i")], "PC"),
        ("选难度", "开局挑难度，你想哪种开场？",
         [("先用简单档听完整段故事", "s"), ("选更难一档琢磨回合", "p")], "PC"),
        ("第一块盘面", "头几场看到石台上铺着格子，你先瞄？",
         [("看回合栏和小地图", "navigation_information_review"), ("看看场地和屋脊画成什么样", "a")], "STONE"),
    ]),
    ("路口怎么选", "同游戏户外不同看点，选支线、声音或目的地", [
        ("落日晚路", "看到发光的圆门和紫色岩壁，你会？",
         [("在圆门旁停一停看天色", "h"), ("点出发，接着往前", "q")], "PORTAL"),
        ("御鲲之后", "御鲲游览时，主线之外还有地方没去。",
         [("去一个没走过的地方", "w"), ("先去已标明的目的地", "q")], "PC"),
        ("工坊经过", "走进天枢工坊，你先留意什么？",
         [("听一会儿这里的环境声", "a"), ("接着找故事要去的地方", "q")], "V18 PC"),
    ]),
    ("伙伴如何留意", "通过初期属性窗、队伍和已有章节人物来选重心", [
        ("头像一排", "角色页底下排了几个队友，你想看哪位？",
         [("切到刚认识的那位", "r"), ("继续研究现在用的人", "b")], "ALLY"),
        ("秋叶入队", "第五章秋叶真人入队，你接着想做什么？",
         [("去属性页看看他的本事", "b"), ("接着看主线怎么写他", "s")], "V19 ALLY PC"),
        ("面板与造型", "队友的数值、模型同时摆眼前，你先看？",
         [("看技能列和属性", "management_status_review"), ("看这个人的衣饰和配色", "a")], "ALLY"),
    ]),
    ("虚构装备构筑", "三个已实现的不同养成选择", [
        ("蓝光武器", "本命武器页亮着蓝光，你先看哪？",
         [("看武器的外形和配色", "a"), ("看升级后会变的数字", "g")], "RELIC"),
        ("新符石", "拿到个新符石，你想放进哪套里？",
         [("试着添进常用的配法", "b"), ("围着它另想一套", "i")], "PC RELIC"),
        ("炼制的材料", "炼制页有几样能用的材料，你想？",
         [("先做自己熟悉的法宝", "b"), ("试一个还没做过的游戏配方", "i")], "PC"),
    ]),
    ("盘面如何浏览", "真实可见的盘面、小地图、提示或退场选择", [
        ("提示挡了一角", "技能说明盖住了一些格子，你会？",
         [("读完说明再往下走", "navigation_information_review"), ("先收起说明看全图", "p")], "V18 GRID"),
        ("回合盘里", "石台上的小地图和角色信息都开着。",
         [("对下小地图上的几处标记", "navigation_information_review"), ("多看一眼有变动的角色栏", "management_status_review")], "STONE"),
        ("退出前想想", "这一局没玩顺，看到退出确认，你会？",
         [("先留在盘面里多试一轮", "t"), ("确认退出，回去想想配队", "b")], "V19 PC"),
    ]),
    ("探索之外的事", "选择愿意停留的任务、收集与休闲体验", [
        ("溪边两个去处", "在苍狼之溪，你想先找幽珀还是去钓鱼？",
         [("去看看幽珀的灵宠", "c"), ("在溪边钓一会儿", "h")], "V18 FISH"),
        ("金蝉树和主线", "金蝉树还能养，主线也能往前走。",
         [("先留一会儿照看树", "g"), ("接着看主角碰上谁", "s")], "PC"),
        ("门旁有角色", "到圆门旁看见有人站着，你会？",
         [("走近看看他头上的提示", "r"), ("留意地形和出发指示", "navigation_information_review")], "PORTAL"),
    ]),
    ("收藏怎么安排", "围绕游戏内背包、灵果页、可见成长选择", [
        ("灵果只能先给一个", "这颗灵果想先给谁？",
         [("给一直在用的那位", "g"), ("给刚入队、想试试的那位", "i")], "V18"),
        ("灵果和旧项", "背包里有了灵果，也有要用的炼制材料。",
         [("先去角色页看灵果栏", "management_status_review"), ("先做攒材料想炼的东西", "q")], "V18 PC"),
        ("两处花材料", "你想养队友，本命武器也能升级。",
         [("先在角色那里推进一项", "g"), ("先看看本命武器的升级", "b")], "PC ALLY RELIC"),
    ]),
    ("剧情一屏", "自己决定看文字、看演出，或为新角色停下来", [
        ("听秋叶的语音", "第一次听到秋叶真人开口，你会？",
         [("听完他怎么说再翻页", "s"), ("看完对白就接着走", "pace_flexible")], "V18 PC"),
        ("看主角还是看异境", "主线进了个陌生地方，你先看什么？",
         [("看角色对这里是什么反应", "r"), ("看看外围能走到哪儿", "w")], "PC"),
        ("通关后做什么", "过了一个章节，新地形和属性页都能看。",
         [("去认新地方的路", "w"), ("打开角色页看成长", "g")], "PC ALLY"),
    ]),
    ("回想故事的开头", "回忆角色、黏住注意的设定与关键角色关系", [
        ("天命之外回想", "回想开篇，你更记得哪样？",
         [("主角不在棋谱上的设定", "s"), ("我起步那会儿就试过的配队", "b")], "PC"),
        ("遇到秋叶", "想起第五章的秋叶真人，你记住了？",
         [("入队这个故事节点", "s"), ("第一次查看他的属性和主动技能", "b")], "V19 ALLY"),
        ("师尊之后", "打过《师尊》那章，你更在意什么？",
         [("霜凌离队之后故事怎么走", "s"), ("少一人之后队伍怎么变", "b")], "V18 PC"),
    ]),
    ("回想旅途中", "真实画面、休闲或地图给人留下的记忆", [
        ("圆门想起", "想起暮色里的圆门，你脑中先浮出？",
         [("圆门透出来的那点光", "a"), ("从那里再出发的期待", "w")], "PORTAL"),
        ("苍狼之溪停留", "回想你在苍狼之溪停留时，想起哪样？",
         [("当时守着溪水钓鱼", "h"), ("在野外找到了幽珀", "r")], "V18 FISH"),
        ("世界图打开", "想起第一次能走大地图，你怀念什么？",
         [("可以不跟着主线走的感觉", "w"), ("地名背后会遇到的支线故事", "s")], "PC"),
    ]),
    ("回想养成", "辨认曾经让自己满意的养成进展", [
        ("装备自己搭过", "想起一套用顺手的符石，你更在意？",
         [("几枚符石终于搭到一块", "b"), ("琢磨过程中试过的新搭法", "i")], "PC RELIC"),
        ("摘到果子", "想起游戏里的第一颗灵果，有意思的是？",
         [("发现藤的位置", "w"), ("常用的队友又长了一点", "g")], "V18"),
        ("常看那位队友", "想起常点进角色页的那位，你记住了？",
         [("角色模型站在画面里的样子", "a"), ("后来人物成长到了什么程度", "g")], "ALLY"),
    ]),
    ("回想一局的感觉", "从游戏本身的回合、环境与盘面回顾出发", [
        ("屋脊棋盘回忆", "回想石台上的那场，你先记起？",
         [("屋脊和盘面合在一起的样子", "a"), ("自己读懂了回合栏的那刻", "p")], "STONE"),
        ("林里氛围", "想起树林里那片发亮的棋格，记得哪样？",
         [("树根围住盘面的画面", "a"), ("当时终于认明白一份技能说明", "p")], "GRID"),
        ("难度感受", "回想刚开始选的难度，你玩得最开心时？",
         [("顺着故事没怎么停下来", "s"), ("慢慢弄明白盘面是怎么回事", "p")], "PC STONE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CELESTIALS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CELESTIAL_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="选择只描述玩家在虚构仙侠世界里的玩法偏好，不推断现实品格、能力或应对方式。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="celestialdescendssteam", title="天临混元", game_ids=["steam-2765320"],
    scope="Steam Windows 已公开的原生单人抢先体验本体；仅采用至 v0.1.9 有资料可证的游戏内情境",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Destined Game Studio 的 Steam Windows 单人本体 2026-07-22 公开抢先体验；官方简中正名《天临混元》，英文入口 Celestial Descends。",
        "2026-11-27 官方公告 v0.1.9 已有 21 至 22 章收束地界，本包不要求进入这两章或等待天界开发。",
        "排除独立试玩、未实装的剧情和结局。游玩过初期菜单、探索和战棋界面的玩家可用对应替换题。",
    ],
    modes=[dict(id='default', label="天临混元 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
