"""Dedicated scenes for the original Steam Windows release of Lords of Ravage.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'LORDSOFRAVAGE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("BASE", "Steam 简中官方产品页",
           "https://store.steampowered.com/app/1830320/Lords_of_Ravage/?l=schinese",
           "Windows 发行、三领主、世界地图随机事件、诏令和神器、部队招募升级及剧情",
           "仅本体正式版本"),
    source("LAUNCH", "101XP 正式发行公告",
           "https://corp.101xp.com/news/lords-ravage-now-available-steam",
           "威胁等级受旅途决定影响，像素 2.5D，三名领主与不同开局和故事",
           "当日正式版概述"),
    source("NEWS", "Steam 官方开发与补丁公告",
           "https://steamcommunity.com/app/1830320/allnews/",
           "首轮贝罗尔德、另两领主解锁、城堡与可建筑升级、战役中解锁圣令",
           "以已上线功能为准"),
    source("ARMY", "部队页正式实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1830320/425db14ed069155bd9170a35daf86064332bc9d9/ss_425db14ed069155bd9170a35daf86064332bc9d9.1920x1080.jpg?t=1774882925",
           "左侧单位格和招募按钮，右侧黑卫士详情、等级与技能树；部队共用等级显示",
           "同 App 官方实机截图，面板、角色和选项仅按图核对"),
    source("BARGAIN", "Bargain 商议事件正式实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1830320/f7716aa06a777b40f7c14a5ef8976071ce62dba6/ss_f7716aa06a777b40f7c14a5ef8976071ce62dba6.1920x1080.jpg?t=1774882925",
           "商议对话，向贵族支付金钱换情报或取消交易，右侧显示资源",
           "同 App 官方实机截图，面板、角色和选项仅按图核对"),
    source("TREE", "战斗法师技能树正式实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1830320/0b803228f671c11e21751fb85d6ee381993cb08e/ss_0b803228f671c11e21751fb85d6ee381993cb08e.1920x1080.jpg?t=1774882925",
           "游戏单位详情下的分支节点和升级确认按钮",
           "同 App 官方实机截图，面板、角色和选项仅按图核对"),
    source("UI", "回合画面正式实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1830320/57a88e005cb4b13fd027940dfe39b2b0c4805e04/ss_57a88e005cb4b13fd027940dfe39b2b0c4805e04.1920x1080.jpg?t=1774882925",
           "下方圣令卡及点数，左下事件记录，右侧列表内含后备",
           "同 App 官方实机截图，面板、角色和选项仅按图核对"),
    source("MEMORY", "Memories 解锁页正式实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1830320/e660399d126396842c1812e5d50b06116867111e/ss_e660399d126396842c1812e5d50b06116867111e.1920x1080.jpg?t=1774882925",
           "记忆碎片以及单位、圣令、神器三个解锁类别与分项花费",
           "同 App 官方实机截图，面板、角色和选项仅按图核对"),
    source("VILLAGE", "Thriving village 村庄事件正式实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1830320/e6d9d3c110f89e81de71f9e62c8f085cadb37fe5/ss_e6d9d3c110f89e81de71f9e62c8f085cadb37fe5.1920x1080.jpg?t=1774882925",
           "繁荣村庄出现，玩家可在古老法术与初代帝国遗物等叙事选项之间表态",
           "同 App 官方实机截图，面板、角色和选项仅按图核对"),
    source("RELIC", "Relics 选择页正式实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1830320/7bfa6a87fe3f68c47d99d65c18eb04445b0a6d58/ss_7bfa6a87fe3f68c47d99d65c18eb04445b0a6d58.1920x1080.jpg?t=1774882925",
           "回合界面叠加神器选择页、查看详情并确认当场选定的神器",
           "同 App 官方实机截图，面板、角色和选项仅按图核对"),
]


GROUPS = [
    ("地图岔路", "临时改道还是跟既定目标", [
        ("当前关卡目标", "贝罗尔德的地图上多了个事件，你先去哪儿？",
         [("先去看看新事件", "w"), ("先推进当前目标", "q")], "BASE"),
        ("暗黑联盟周边的威胁", "地图威胁升上来了，你还去看新地点吗？",
         [("去一趟，看看它有什么", "w"), ("先走原定路线", "management_status_review")], "LAUNCH"),
        ("限时地图事件", "地图上刚出现一个没见过的事件，你只够跑一处。",
         [("先去看陌生事件", "w"), ("去原本想走完的那条路", "q")], "BASE"),
    ]),
    ("事件现场", "在事件给出的明确选项中作答", [
        ("贵族交涉", "贵族开价卖情报，你正想留钱招新人。怎么选？",
         [("付钱，听听消息", "p"), ("取消交易，钱留着招人", "g")], "BARGAIN"),
        ("繁荣村庄", "村子平安得有些奇怪。你更想查哪个猜想？",
         [("村民会用古老法术", "p"), ("村子藏着初代帝国遗物", "s")], "VILLAGE"),
        ("贝罗尔德的地图事件", " 路边的随机事件给了几个选择，你会先做什么？",
         [("读完事件再定", "s"), ("先看看选项旁的资源变化", "management_status_review")], "BASE"),
    ]),
    ("花资源", "在本体部队界面决定培养或招募", [
        ("队伍名单", "金钱刚攒够，你想给现有队员升级，也想招新人。先做哪个？",
         [("升级常用队员", "g"), ("招个没试过的单位", "b")], "BASE"),
        ("黑卫士单位卡", "部队页刚看完黑卫士的详情，你接着开哪项？",
         [("开黑卫士的技能树", "g"), ("打开招募页看新人", "b")], "ARMY"),
        ("基础队伍升级", "升一级能提高整队数值，你又看中了一个新单位。有限的钱先花哪儿？",
         [("先把常用的这队练起来", "g"), ("先让新单位加入", "i")], "ARMY"),
    ]),
    ("城堡建筑", "主动查看城堡及地图下一步", [
        ("领主城堡", "回到贝罗尔德的城堡，你先看哪儿？",
         [("看看城堡还能升级什么", "y"), ("准备继续下一段旅程", "q")], "NEWS"),
        ("城堡新建筑", "城堡能建东西了，你会怎么处理这个提示？",
         [("先翻建筑，挑个以后用得上的", "y"), ("先放着，出城看新的事件", "w")], "NEWS"),
        ("领主初次使用", "刚换到另一位领主，你先熟悉什么？",
         [("看这位领主的城堡能做什么", "y"), ("从新领主的故事开始玩", "r")], "NEWS"),
    ]),
    ("单位成长", "在单位卡和树之间找不同的比较重点", [
        ("黑卫士详情", "点开黑卫士的单位卡，你最先读哪一块？",
         [("读他的本领说明", "p"), ("看当前数值和等级", "g")], "ARMY"),
        ("战斗法师新节点", "战斗法师的技能树还有一条没点亮的分支。你会？",
         [("看看新分支会给什么", "b"), ("沿着用顺的分支继续", "g")], "TREE"),
        ("替换角色前", "技能树顶部排着几位单位头像，你想看看谁值这次升级。",
         [("挨个翻，看看还没培养过的", "w"), ("先看最常带的两位", "g")], "TREE"),
    ]),
    ("圣令牌界面", "熟悉回合中的界面与选择节奏", [
        ("圣令牌序", "回合底下出现一张刚解锁的圣令，你会怎么安排？",
         [("抽空试试这张新牌", "i"), ("这轮用熟悉的牌，过后再试", "t")], "UI"),
        ("剩余圣令点数", "快到下一回合了，你忘了刚刚用过哪张圣令。先看什么？",
         [("翻左下角的记录", "game_recording"), ("看手牌和剩余点数", "management_status_review")], "UI"),
        ("圣令解锁后", "这局刚解锁一条圣令，你下一场想带着什么目标？",
         [("留意这条圣令有什么效果", "f"), ("先把拿手的组合用顺", "t")], "NEWS"),
    ]),
    ("神器选择", "探索单件详情还是比较整组", [
        ("轮到选神器", "神器页弹出来了。你先读一个全新的，还是先确认常用的？",
         [("读新神器的词条", "p"), ("先把熟悉的几件选好", "b")], "RELIC"),
        ("记忆碎片与神器", "碎片够解锁一个内容，你刚好没试过新圣令。",
         [("开一件自己看中的神器", "c"), ("开条新圣令下局用", "i")], "MEMORY"),
        ("神器与养成", "一路上拿到一件效果陌生的神器，你接着会？",
         [("看看能不能围绕它换一套搭配", "b"), ("保持原计划，先把老队员练好", "g")], "BASE"),
    ]),
    ("结束前复盘", "选下一次观察的重点", [
        ("回合记录", "一轮打完，你发现几条变化没看清。接下来留意什么？",
         [("看左下角的记录，找变化从哪来的", "game_recording"), ("盯着右侧队伍状态看下一轮", "management_status_review")], "UI"),
        ("回忆页解锁", "回到回忆页，这回能用碎片换一项新内容。你买什么？",
         [("换之前没见过的单位", "c"), ("挑一条想亲手试试的圣令", "i")], "MEMORY"),
        ("另一个故事", "贝罗尔德这轮告一段落，另两位还没都解锁。下一回你更想怎么开？",
         [("先换一条没走过的路", "w"), ("沿用顺手的开局，把故事接下去", "q")], "NEWS"),
    ]),
    ("角色动机", "回想最受触动的领主叙事片段", [
        ("贝罗尔德变化", "想到贝罗尔德，你更记得他过去的身份，还是他现在的样子？",
         [("曾经受人敬重的他", "s"), ("现在让我想代入的黑暗领主", "r")], "BASE"),
        ("扎弗里斯的研究", "走过扎弗里斯的剧情，哪点你更想弄明白？",
         [("亲近之人的离去如何影响他", "s"), ("他后来在禁忌魔法里找到了什么", "p")], "BASE"),
        ("阿兹妮娅追寻", "回想阿兹妮娅，你更想听哪段故事？",
         [("她如何成了恶魔指挥官", "s"), ("她自己为什么也在追那件神器", "r")], "BASE"),
    ]),
    ("旅途回味", "辨认最留在脑中的事件效果", [
        ("威胁升高", "这趟旅程过后，你更容易记住哪类瞬间？",
         [("做完选择，威胁等级变了", "f"), ("路上遇到意料之外的支线", "w")], "LAUNCH"),
        ("幕后商议", "想到买情报那段，你关心的是成交值不值，还是贵族想要什么？",
         [("我手里的钱花得值不值", "management_status_review"), ("这些贵族为什么找我谈", "s")], "BARGAIN"),
        ("村庄之谜", "玩过繁荣村庄事件后，你还惦记哪一部分？",
         [("石沉大海的另一条猜想", "p"), ("这座村子平静得出奇的感觉", "s")], "VILLAGE"),
    ]),
    ("画面与角色情绪", "回想亲见的视觉形象和故事", [
        ("贝罗尔德的像素世界", "回想贝罗尔德经过的那些像素场景，哪样你记得清楚？",
         [("路上的树林、山地和遗迹", "w"), ("他一身黑甲的领主形象", "a")], "LAUNCH"),
        ("黑卫士立绘", "黑卫士的单位介绍页里，哪样让你多看了一眼？",
         [("黑卫士的铠甲和轮廓", "a"), ("单位文字里提到的黑暗联盟身份", "s")], "ARMY"),
        ("亡灵与恶魔", "看过几位领主后，你更容易凭什么认出他们？",
         [("美术上的颜色和外形", "a"), ("各自寻找神器的缘由", "s")], "BASE"),
    ]),
    ("再次开局", "回忆什么最能带来下次开档的理由", [
        ("同领主新地图", "就算还玩贝罗尔德，重新开一局时你最等着什么？",
         [("看这回地图上冒出什么事", "w"), ("把上次走通的养成再做得顺些", "t")], "BASE"),
        ("回忆页收藏进度", "看过回忆页三个类别，你最想慢慢补全哪一块？",
         [("把没解锁过的队员找齐", "c"), ("解锁更多圣令试搭配", "b")], "MEMORY"),
        ("三人同一件神器", "如果再走一段，你更想追同一位领主的下一步，还是看另一位的视角？",
         [("接着看熟悉领主做什么", "r"), ("等新领主解锁，看看他的故事", "s")], "NEWS"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'LORDSOFRAVAGES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'LORDSOFRAVAGE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只问正式本体中已见过的虚构剧情、事件、回合界面和养成取舍。事件受当局生成和触发条件限制，可换到首周目场景。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="lordsofravagesteam", title="毁灭之王 / Lords of Ravage", game_ids=["steam-1830320"],
    scope="2025 年 10 月发行的 Windows 单人本体。贝罗尔德是首位可玩领主，另两名及部分内容需解锁。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "2025-10-15 正式发行，商品名采用 Steam 简中同 App 双语名；不混独立序章 Dread Knights。",
        "活动场景须已见到相应事件，所有题位含不需解锁其他领主的常规替题。",
    ],
    modes=[dict(id='default', label="毁灭之王 / Lords of Ravage · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
