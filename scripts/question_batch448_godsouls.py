from question_authoring import SIGNALS, pack


PREFIX = "GODSOUL"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "苏州天魂简体中文 Windows 正式页面", "https://store.steampowered.com/app/1952440/?l=schinese", "official_store", "卡奥斯、守护灵、堕神、熔岩、冰原、洞窟、冥府、游戏内召唤/技能、另列衣装。", "原生 Windows 本体"),
    reference("LAUNCH", "苏州天魂中国时区正式发行公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4979322040019838389", "official_documentation", "北京时间 2022-12-02 独立 Steam 正式发行。", "同一 Windows Steam 本体"),
    reference("PLAY", "中文 PC 通关与系统实玩评价", "https://steamcommunity.com/app/1952440/reviews/?browsefilter=toprated&filterLanguage=schinese", "firsthand_gameplay", "开局、巨像关、滨海城市夕阳和雪，星魂、商人、宝石、本体服装材料、无尽回廊。", "原生 PC 简中玩家"),
    reference("ROLES", "Windows 角色、装备和关卡体验", "https://store.steampowered.com/app/1952440/God_Souls/?curator_clanid=27162873&l=schinese", "firsthand_gameplay", "可操作双主角、技能升级、锻造/嵌宝石、第一关巨像、有各自入场演出。", "已发布 Steam 单人同版"),
    reference("MODE", "Windows 无尽和限时玩法实测", "https://store.steampowered.com/app/1952440/_God_Souls/?curator_clanid=40358253&l=schinese", "firsthand_gameplay", "解锁无尽模式和限时赏金、叙事洛基与堕神、本体奖励服装、宝石材料。", "PC 进度解锁模式"),
    reference("NEWS", "开发者运营与道具术语的正式说明", "https://steamcommunity.com/app/1952440/allnews/?l=schinese", "official_documentation", "技能符文、装备强化石、鬼神晶石、灵魂碎片；不引用旧礼包兑换。", "正式本体中文"),
    reference("BUILD", "Steam Windows 独立公开构建", "https://steamdb.info/app/1952440/depots/", "community_reference", "Windows 公共分支 10000071、Demo/服装另列。", "Steam 正式版"),
]


SLOTS = [
    ("卡奥斯刚醒来", "剧情为地狱苏醒和北欧融合虚构背景。", [
        ("卡奥斯刚在地狱醒来，你会先留意什么？", "STORE ROLES",
         [("想知道他为什么会到这儿", "s"), ("先认周围和画面上的提示", "p")]),
        ("第一次看到卡奥斯的守护灵，你会先看哪边？", "STORE ROLES",
         [("想知道它和卡奥斯怎么认识", "r"), ("想看看它出场时的画面变化", "a")]),
        ("开场讲到洛基和堕神，你会记住哪一条？", "STORE MODE",
         [("这场事为什么能隔这么久回来", "p"), ("卡奥斯后来要怎么走出这个开头", "s")]),
    ]),
    ("双主角的实际体验", "伊丝特可用后按角色偏好，不写攻击步骤。", [
        ("卡奥斯和伊丝特都能用时，你先想玩谁？", "STORE ROLES",
         [("卡奥斯，继续弄懂这条故事", "r"), ("伊丝特，想试她的角色节奏", "i")]),
        ("另一位主角刚能出场，你愿意当场换吗？", "ROLES",
         [("换，看看同一套游戏怎么变", "i"), ("先接着用眼下顺手的那位", "t")]),
        ("伊丝特可用的技能效果不同，你先管什么？", "ROLES STORE",
         [("挑自己最能看清反馈的一套", "f"), ("挑看着能搭出新养成的一套", "b")]),
    ]),
    ("点亮养成栏", "星魂、技能符文、升级和基础菜单都是 PC 特征。", [
        ("攒了第一批技能符文，你先用在哪？", "ROLES NEWS",
         [("升自己最常用的一项", "g"), ("学没试过的新能力", "i")]),
        ("第一次打开星魂页，你会先看什么？", "PLAY STORE",
         [("看看这几个数值是怎么分的", "p"), ("找跟当前角色更合的开局方向", "b")]),
        ("点完技能回到关卡，你先试哪部分？", "ROLES PLAY",
         [("试刚学的招，看动作顺不顺", "f"), ("看常用技能升一级有什么差别", "t")]),
    ]),
    ("锻造与宝石", "全部通过虚构游戏菜单，素材有限是局内例子。", [
        ("手头材料只够一次，你先锻造还是镶宝石？", "ROLES PLAY",
         [("先锻造，想给角色换套新装备", "g"), ("镶宝石，让旧装备补上所缺的数值", "b")]),
        ("拿到不同属性的宝石，你先看什么？", "ROLES PLAY",
         [("它和常用角色的配置能不能搭", "b"), ("看看还有多少没见过的宝石", "c")]),
        ("强化石只够一项，换新角色前你会先花吗？", "NEWS ROLES",
         [("给眼下这位先升一项", "g"), ("留着，等另一人的界面也看过", "y")]),
    ]),
    ("金币、商人和战力提示", "实机商人和资源，非现实理财。", [
        ("滨海城商人手里有稀有材料，你会先买吗？", "PLAY",
         [("买，想早点完成正在做的装备", "g"), ("先留金币，等后面再比", "y")]),
        ("才从关卡带回一笔金币，你会马上用掉吗？", "PLAY ROLES",
         [("先补下次最需要的材料", "y"), ("继续开关，凑到想买的再来", "q")]),
        ("页面上有战力数字和具体宝石值，你先看哪一处？", "PLAY ROLES",
         [("看战力有没有朝想要的方向涨", "g"), ("看具体是哪颗宝石改变了配置", "p")]),
    ]),
    ("早期巨像关和场景镜头", "只问虚构巨像、视角及复古关卡，不含真实暴力方法。", [
        ("第一关的巨像出现时，你先留意什么？", "ROLES PLAY",
         [("它比周围的景物高出多少", "a"), ("镜头下一步打算让我往哪儿去", "q")]),
        ("从巨像内部走到外面，你想先看什么？", "ROLES PLAY",
         [("前后场景是怎样接到一起的", "p"), ("再向上看看会到什么地方", "w")]),
        ("头一次看到关卡里的定格登场，你会停一眼吗？", "ROLES STORE",
         [("想看造型跟前面那只差什么", "a"), ("先跟住接下来的游戏提示", "f")]),
    ]),
    ("滨海城与区域过渡", "滨海城天气变化与其他地图比较，不要求任一后段。", [
        ("第一章出去见滨海城了，你会先去哪？", "PLAY",
         [("沿城边走走，看看夕阳水面", "a"), ("先去商人附近，把包里东西处理好", "y")]),
        ("滨海城下了雪，原先走不了的路开了。你试吗？", "PLAY",
         [("去看没去过的那一段", "w"), ("先查还缺哪个强化再走主线", "g")]),
        ("下一段换到熔岩或冰原，你更愿意先看哪里？", "STORE ROLES",
         [("先看地形和颜色有什么变化", "a"), ("先找这片区域的正式去路", "q")]),
    ]),
    ("模式解锁后的选择", "无尽与赏金条件，下层用基础选择。", [
        ("无尽回廊开了，你会先尝试一轮吗？", "MODE PLAY",
         [("会，想看看自己能走到哪层", "k"), ("先过一段故事，再考虑新模式", "s")]),
        ("限时赏金开放了，你最想从里面试什么？", "MODE",
         [("看看不同规则的游玩节奏", "i"), ("先看看有没我缺的解锁材料", "c")]),
        ("早期一关过了还有东西能升，你现在开下一关吗？", "ROLES STORE",
         [("先在界面把能用的奖励配好", "y"), ("先看看下一段的景物和剧情", "w")]),
    ]),
    ("回想开头与场景", "首关地狱、巨像，以及冰原晚替代。", [
        ("想起卡奥斯从地狱醒来，最鲜明的是哪一处？", "STORE ROLES",
         [("地下的暗色和空旷感", "a"), ("他醒来时还不知道后面该去哪", "s")]),
        ("说到第一关的巨像，你最记得哪一点？", "ROLES",
         [("角色像是站在一个大场景里面", "a"), ("路线从巨像里面一路接到外面", "p")]),
        ("冰原和熔岩大地，你更愿意回想哪种体验？", "STORE",
         [("冷暖场景换过去时的反差", "a"), ("跨到新地形，路又要重新认", "w")]),
    ]),
    ("回想双主角和菜单回报", "早期成长和常用配列可答。", [
        ("试过两位主角后，你最想留下哪种差别？", "ROLES",
         [("正好各有自己顺手的地方", "t"), ("同一套系统能改成另一种配法", "b")]),
        ("第一次强化明显起效，你最记得什么？", "ROLES NEWS",
         [("原来费劲的那一段终于顺了", "g"), ("菜单里的变化在画面里看得出来", "f")]),
        ("哪种时候最想把手头宝石留下？", "ROLES PLAY",
         [("终于凑出想要的角色属性", "b"), ("这颗是从喜欢的一段关卡捡到的", "c")]),
    ]),
    ("回想去哪一处值得再开", "地图、模式和节奏各有动机。", [
        ("回看滨海城时，你最想留哪个场景？", "PLAY",
         [("夕阳照在水面上的第一眼", "a"), ("下雪后才走得到的那几条路", "w")]),
        ("打过无尽回廊后，最让你愿意再进一次的是？", "MODE PLAY",
         [("想超过自己原来停下的层数", "k"), ("想用最近配的新装备看看变化", "b")]),
        ("找到能用的技能符文以前，你最爱盯什么？", "NEWS ROLES",
         [("看每趟攒回来的材料进度", "c"), ("想哪项技能升起来更适合角色", "b")]),
    ]),
    ("回想幻想故事的味道", "作品特定人物与道具真实座落。", [
        ("如果只给朋友看开头，你会挑哪段？", "STORE MODE",
         [("洛基和堕神的世界是怎么交代的", "s"), ("卡奥斯开篇出来后的暗黑画面", "a")]),
        ("开一轮很短的回顾，你最想做什么？", "ROLES PLAY",
         [("把还没用过的新技能多试几下", "i"), ("再走走开头熟悉的关卡", "w")]),
        ("玩到守护灵多起来时，你觉得哪部分更耐看？", "STORE NEWS",
         [("每位守护灵亮相的感觉不同", "a"), ("卡奥斯和它们的力量怎么连起来", "s")]),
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
            'interpretation_boundary': "只用卡奥斯、伊丝特、北欧魔幻关卡、装备成长 UI 和内置独立模式。Demo、限时礼包码与付费衣装分开，官方网络要求依原页面，不保证外部服务。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.god-souls", "魂之起源 God Souls", ["steam-1952440"],
    "苏州天魂网络科技股份有限公司原生 Windows Steam 正式本体，商店时区 2022-12-01、开发者中国时区 12-02，简体中文，public 10000071。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("伊丝特采用官方商店发行名。",
           "后期城市、无尽回廊和限时赏金都提供基础取舍替换。",
           "保留非露骨型场景、原生游戏内数值与界面，无现实武器或暴力步骤。",),
)]
