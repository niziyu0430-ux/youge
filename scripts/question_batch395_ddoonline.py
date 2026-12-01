from question_authoring import SIGNALS, pack


PREFIX = "DDONATIVE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("PC", "Standing Stone Games 运营的 Steam PC 商品和中文评测", "https://store.steampowered.com/app/206480/Dungeons__Dragons_Online/?curator_clanid=4944830&l=schinese", "official_store", "Windows 免费下载、215 简中评测快照、游戏语言与独立国际版。", "Steam 下载包不是实时游戏服务器版本。"),
    reference("ABOUT", "Standing Stone Games 基础游戏介绍", "https://www.ddo.com/about?lang=gb", "official_docs", "独行、同伴和六人队、非线性任务、角色定制、转生和公会飞船。", "不用顶级团本或资料片假设。"),
    reference("LIVE", "Standing Stone Games 当前公开版 82.1", "https://www.ddo.com/update-notes/ddo-update-82-1-release-notes", "official_update", "2026 年 11 月 4 日正式更新，实时 PC 版本边界。", "题目不用限期活动。"),
    reference("SERVERS", "官方 64 位世界迁移说明", "https://www.ddo.com/news/ddo-64-bit-transfer-instructions?locale=en_US", "official_docs", "Shadowdale、Thrane、Cormyr、Moonsea 正式世界，原 32 位世界无正常游玩。", "题目不涉账号或转移步骤。"),
    reference("GUIDE", "Daybreak 官方媒体资料和角色成长说明", "https://assets-cdn.daybreakgames.com/uploads/dcsclient/000/000/314/201.pdf?v=1.0", "official_material", "人类、矮人和职业范例、行动点、种族/职业树、艾伯伦和风暴港。", "不沿用旧种族总数和付费清单。"),
    reference("PATH", "DDO 角色路线与自定义官方说明", "https://www.ddo.com/update-notes/ddo-update-5-release-notes", "official_update", "角色预设路线、训练师处改为自行选择成长。", "稳定的角色界面前提。"),
    reference("KORTHOS", "官方柯索斯新玩家剧情", "https://www.ddo.com/update-notes/ddo-module-8-release-notes", "official_update", "海滩、岩洞、小岛、非玩家同伴、雪峰。", "用新的实机资料交叉核对。"),
    reference("QUESTS", "2026 柯索斯岛现行流程", "https://www.youtube.com/watch?v=uULPF20gNu4", "firsthand_playthrough", "仓库卷轴、坎尼斯水晶、村庄酒馆和野外学院遗址段、Redemption、Misery's Peak 等。", "只用任务身份、叙事与安全的游戏内选择。"),
    reference("GROTTO", "Sarge_USA 柯索斯仓库卷轴实际演示", "https://www.youtube.com/watch?v=nl8SljrRBjw", "firsthand_playthrough", "林纳斯委托、藏卷轴的仓库、游戏内地砖谜题。", "不教授现实绕开门禁或类似方法。"),
    reference("WATER", "GameBanshee：风暴港水道支线实录", "https://www.gamebanshee.com/dndonline/walkthrough/waterworks.php", "firsthand_playthrough", "风暴港、下水道 Lost Seekers、守卫 Tember 与失踪阿洛斯/维恩。", "剧情一直沿用，只取地图、人物和故事。"),
    reference("SOCIAL", "Steam 玩家界面实测与任务难度", "https://steamcommunity.com/sharedfiles/filedetails/?id=134621261", "firsthand_playthrough", "冒险汇编、任务重复、社交 LFM、难度、界面及组队确认。", "难度需已解锁；旧付费级别或具体数值不使用。"),
    reference("HIRE", "DDO 官方免费版和雇员契约公告", "https://www.ddo.com/update-notes/ddo-update-0-release-notes", "official_update", "柯索斯有低级雇员商人，契约可带进任务实例，难度与可选目标。", "早期机制只在现行官网与版本互查后使用。"),
    reference("FAVOR", "DDO 冒险汇编与赞助方公告", "https://www.ddo.com/update-notes/ddo-module-2-release-notes", "official_update", "资助方声望、Kundarak 银行、Coin Lords 背包、任务分类和声望奖励。", "按现代帮助与在场 NPC 提示，回避旧精确门槛。"),
    reference("BAGS", "Standing Stone Games 宝石袋和收藏袋指南", "https://www.ddo.com/guides/collectible-and-gem-bags", "official_docs", "风暴港传送点旁玛丽、小包整理、卖宝石和收藏。", "原页小收藏袋行误写小宝石袋，题只明确小宝石袋的发放 NPC。"),
    reference("CRAFT", "现版精华制作官方指南", "https://www.ddo.com/guides/ddo-essence-crafting-guide", "official_docs", "工坊位置、工会飞船上可用工作台、精华、拍卖、收集物和最低等级碎片。", "2026 实装，只用普通饰品 UI。"),
    reference("REINC", "英雄会堂转生说明", "https://www.ddo.com/guides/ddo-reincarnation-guide", "official_docs", "市场到英雄会堂、小型与英雄转生、心得保留和奖励取舍。", "不使用旧终局等级、限时条款和具体重置命令。"),
    reference("AIR", "公会飞船与设施官方指南", "https://www.ddo.com/guides/airship-guide", "official_docs", "飞船舱层、权限制、工坊、雇佣者酒馆和其他设施。", "涉及布置须具备相应公会权限。"),
    reference("MOUNT", "DDO 背包坐骑收藏官方说明", "https://www.ddo.com/update-notes/ddo-update-48-5-release-notes", "official_update", "马厩收藏同服角色共享，支持切换。", "题目不指定付费外观。"),
    reference("ZH", "Steam 简体本作商品译名", "https://store.steampowered.com/app/206480/Dungeons__Dragons_Online/?curator_clanid=3866691&l=schinese", "official_store", "《龙与地下城在线》、风暴港、简中玩家从国服到国际服称呼。", "用于名称和语言边界。"),
    reference("DEPOT", "Steam 启动器分发信息", "https://steamdb.info/app/206480/depots/", "platform_record", "初次下载包 Windows public 8727642，与在线版本独立。", "不等同游戏资源最新补丁。"),
]


SLOTS = [
    ("初次建角与训练", "角色具体可选种族和成长框架。", [
        ("DDO 捏新号时想选个好认的起点。你先看人类，还是矮人？", "GUIDE ABOUT",
         [("选人类，先把心思放在职业上", "y"), ("选矮人，想玩出角色自己的样子", "r")]),
        ("在 DDO 建好职业，接着可以走预设路线，也能自己分。你怎么开始？", "ABOUT PATH",
         [("先用预设，去柯索斯熟悉游戏", "w"), ("每项自己选，先弄清这一套", "b")]),
        ("升级后多了行动点。你更想先打开哪棵树？", "GUIDE ABOUT",
         [("种族树，看看这个角色独有的东西", "r"), ("职业树，接着完善原来的想法", "b")]),
    ]),
    ("柯索斯的村子和任务", "以可独立接取的前期游戏正篇选择。", [
        ("柯索斯村的仓库卷轴和坎尼斯水晶都有人托付。你先做哪个？", "KORTHOS QUESTS GROTTO",
         [("去仓库，想看看龙的卷轴是什么", "p"), ("先接坎尼斯水晶，看看村里为什么在乎它", "s")]),
        ("进入仓库后地上有一片谜题地砖。你会先盯哪里？", "GROTTO",
         [("先把整块地砖的关系看清", "p"), ("从眼前一块开始试，边试边看变化", "i")]),
        ("村里得到酒馆的许可后，刚能走进柯索斯野外。你先做什么？", "KORTHOS QUESTS",
         [("去看岛上的风景和岔路", "w"), ("去做日志里已经接到的外出委托", "q")]),
    ]),
    ("岛到港口的任务节奏", "地图分支、找人和结束旧篇。", [
        ("柯索斯野外开了，日志上已有 Redemption。你先去哪？", "QUESTS KORTHOS",
         [("跟着任务找坎尼斯工坊", "q"), ("先去没走过的路看看", "w")]),
        ("走到 Misery's Peak 一带，有剩余时间。你先开始任务，还是看看雪山？", "KORTHOS QUESTS",
         [("进任务，想听雪峰这一章怎么结束", "s"), ("先逛附近，把地形看明白", "w")]),
        ("第一次在风暴港接到水道失踪委托。你想先做什么？", "WATER PC",
         [("去听守卫怎么说阿洛斯的事", "s"), ("先在港口逛一圈，熟悉地图再回来", "w")]),
    ]),
    ("开门前的单人和组队选择", "从社交功能、低阶雇员和实例难度分岔。", [
        ("柯索斯村能买低级雇员契约。准备进一个可独玩的任务，你怎么选？", "HIRE ABOUT",
         [("带上一个雇员，和 NPC 一起走", "h"), ("自己走，想在每个房间多看会儿", "w")]),
        ("风暴港刚接的任务已有队伍招人。你会怎么进？", "SOCIAL ABOUT",
         [("去社交面板申请现成的队", "o"), ("先按自己的节奏单独进去", "w")]),
        ("做过一次的任务，普通和困难都亮着。下一趟你想怎么跑？", "SOCIAL ABOUT",
         [("留普通档，回去补遗漏的剧情", "s"), ("换困难档，看看自己熟不熟", "t")]),
    ]),
    ("冒险汇编、赞助方和奖励", "角色进度表明确的用途与时机。", [
        ("开冒险汇编后，眼下想在风暴港接一单。你先看哪栏？", "FAVOR SOCIAL",
         [("看任务列表，找之前没去过的", "w"), ("看声望页，补快到下一档的赞助方", "g")]),
        ("金币领主的声望快够了，日志里还有陌生任务。你今晚先做哪个？", "FAVOR SOCIAL",
         [("先补金币领主，想把角色背包开大点", "y"), ("先去新任务，声望以后再补", "w")]),
        ("已经收到昆德拉克的声望奖励信。你先去找代表，还是去接下个任务？", "FAVOR",
         [("去领角色的银行空间", "g"), ("先把约好的那趟任务走完", "q")]),
    ]),
    ("风暴港的袋子、拍卖和相互交换", "处理实际收藏、空格和材料来源。", [
        ("风暴港回柯索斯的传送点附近，玛丽给了小宝石袋。你会怎么用它？", "BAGS",
         [("先把一路捡的宝石集中起来", "y"), ("回城卖袋里的宝石，先腾点空间", "g")]),
        ("角色背包收藏物快塞满了。你想先怎么处理？", "BAGS CRAFT",
         [("换容量大的收藏袋，把材料留住", "c"), ("挑用不到的跟熟人交换", "o")]),
        ("一枚首饰缺收藏物才能做，你更愿意去哪儿找？", "CRAFT",
         [("去拍卖行看有没有缺的那种", "y"), ("去平时能捡到收藏物的任务找找", "w")]),
    ]),
    ("现版精华制作中的排期", "跟真钱无关的虚构制作取舍。", [
        ("换下来的普通饰品能拆成精华。到制作大厅后，你准备怎么处理？", "CRAFT",
         [("拆成精华，为以后攒材料", "g"), ("先留着，回去还能换着戴", "b")]),
        ("给小号做饰品时，等级碎片能定最低使用等级。你怎么选？", "CRAFT",
         [("选它现在就戴得上的等级", "h"), ("选之后才够的等级，先给它留好", "y")]),
        ("公会飞船装好了制作台。做饰品时，你更愿意去哪儿？", "CRAFT AIR",
         [("留在船上，顺便看看大家都在不在", "o"), ("去昆德拉克的制作大厅慢慢看", "w")]),
    ]),
    ("转生前、坐骑与公会场景", "以不同实际菜单处理长期角色。", [
        ("英雄会堂里已经满足小型转生条件。你会重配属性，还是沿用现在的角色？", "REINC",
         [("重配一遍，保留任务和装备", "b"), ("先沿用这一套，接着跑原来的任务", "s")]),
        ("老号能英雄转生了，你更愿意现在转，还是把当前进度多走一阵？", "REINC ABOUT",
         [("开始新的一生，想试另一个职业", "r"), ("把这轮任务和声望留着，继续玩", "q")]),
        ("背包马厩页能用同服收来的坐骑。新号出门你准备选哪匹？", "MOUNT",
         [("拿老号最常用的那匹", "h"), ("从收藏里选一匹以前少用的", "c")]),
    ]),
    ("小岛和风暴港的初次印象", "从已发生的具名地景或叙事选一段。", [
        ("回想柯索斯开篇，哪一幕最像你第一次玩 DDO？", "KORTHOS QUESTS",
         [("刚从海滩上醒来，跟着几个人进岩洞", "s"), ("村门开了，第一次见到外面的雪地", "a")]),
        ("仓库卷轴拿到以后，你最想回看哪一处？", "GROTTO",
         [("地砖终于对上的那一刻", "p"), ("林纳斯拿回卷轴后说了什么", "s")]),
        ("风暴港水道的失踪故事里，你更想重听哪段？", "WATER",
         [("守卫一开始说两个人为何失踪", "s"), ("后来路上拼出阿洛斯和维恩各去了哪儿", "p")]),
    ]),
    ("队伍口味和跑团式旁白", "从可实见的多人气氛、DM 旁白与自己去探索。", [
        ("想起 DDO 副本的地下城主持人旁白，你当时更喜欢怎么听？", "ABOUT SOCIAL",
         [("停一下，把刚发现的故事听全", "s"), ("保持走动，让旁白跟着脚步过", "w")]),
        ("柯索斯和朋友组过队后，更愿意保留哪种走法？", "KORTHOS ABOUT SOCIAL",
         [("边走边说各自看到什么", "o"), ("各自慢慢看，出来再聊这一趟", "h")]),
        ("组过临时队之后，哪种队伍最容易让你下次还想跟？", "SOCIAL ABOUT",
         [("愿意让新手听完旁白的队", "o"), ("开组就写明任务和难度的队", "y")]),
    ]),
    ("换号、再造与回看成长", "对照本作具体成长界面决定想保留的体验。", [
        ("回想自己的第一个 DDO 角色，你为什么愿意再建一个？", "ABOUT GUIDE",
         [("看不同种族在这个世界里是什么样", "r"), ("让下个角色改用另一套加点树", "b")]),
        ("如果做过英雄转生，你最记得哪一步？", "REINC",
         [("重新定种族职业的那会儿", "r"), ("发现之前这一生真的留了一个奖励", "g")]),
        ("第一次自己在制作大厅把首饰做成后，你更想记住哪个环节？", "CRAFT",
         [("刚好配齐不同类别收藏物的时候", "c"), ("成品等级终于跟自己的角色合上的时候", "b")]),
    ]),
    ("飞船、城里的熟人和出门", "用可见的场景回忆游戏生活。", [
        ("公会船上待过一阵后，哪个地方最有回去的感觉？", "AIR",
         [("雇佣者酒馆，路过也能歇一会儿", "h"), ("工坊舱，凑到一起各忙各的", "o")]),
        ("如果回风暴港待十分钟，你想先回哪？", "PC BAGS FAVOR",
         [("去玛丽附近的码头逛一圈", "w"), ("看看自己存的收藏物和银行里的东西", "c")]),
        ("角色做到不少赞助方的任务后，你觉得哪张表更像是自己的记录？", "FAVOR SOCIAL",
         [("那些多次回来给奖励的赞助方", "g"), ("任务栏里一起走过的那串地名", "s")]),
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
            'interpretation_boundary': "以国际客户端里的虚构角色、风暴港、柯索斯、冒险汇编和公会系统作答。没有体验某处时可换题。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.dungeons-and-dragons-online", "龙与地下城 Online", ["steam-206480"],
    "Standing Stone Games Steam Windows 国际服《龙与地下城 Online》，查证 82.1，四个 64 位正式世界。以下用仍在运行的基础内容。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("中文社区称 DDO、龙与地下城 Online、龙与地下城OL，Steam 简体商品说明亦用《龙与地下城在线》，无简体客户端。",
           "2008 年已停运的中国大陆旧运营服只用来核通称。国际服首次下载启动器与登录后服务器实际游戏更新分开编号。",
           "仅用常设剧情和免费区玩法，明确等级、权限与接触前提，季节活动和需购买的资料片不作为题干。",),
)]
