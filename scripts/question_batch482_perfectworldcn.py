from question_authoring import SIGNALS, pack


PREFIX = "PWCN482"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("download", "完美世界官方 Windows 完整客户端下载", "https://world2.wanmei.com/download/index.shtml", "official_documentation", "本土《完美世界》原生客户端和完美通行证。", "为用户实际可得的官方PC入口。"),
    reference("live", "国服 2026-11-26 运营更新", "https://world2.wanmei.com/article_news/gonggao/20261125/89293.shtml", "official_documentation", "普通服与经典服均见；当前版本要求高于3657，双服帮派图标与仓库拆分。", "不使用经典服独有附录。"),
    reference("newrace", "国服普通服的独有飞行器", "https://world2.wanmei.com/article_news/gonggao/20261118/89276.shtml", "official_documentation", "普通服有炎、影、墨族对应的飞行器。", "只取这些种族确切存在，不问限时活动和次数。"),
    reference("profile", "完美世界官网角色个性化", "https://world2.wanmei.com/info/characteristic/selfhood.shtml", "official_documentation", "创建职业、预设外观、微调、全视角旋转。", "不使用旧账号上限或定制截止时间。"),
    reference("race", "完美世界官网种族资料", "https://world2.wanmei.com/info/introduce/tribe.shtml", "official_documentation", "原生武侠、法师、妖兽、羽灵、羽芒、妖精和个人形态、宠物。", "只取国服基础经典职业和虚构差异。"),
    reference("start", "完美世界官网首个角色升级", "https://world2.games.wanmei.com/infor/20100810/54092.shtml", "official_documentation", "升级有可分配属性点，预设属性列、NPC学技能。", "不采用旧版固定点数。"),
    reference("map", "国服地图追踪设定", "https://world2.wanmei.com/info/introduce/maps.shtml", "official_documentation", "无缝地图、设置追踪点。", "只用游戏内地图。"),
    reference("port", "国服驿站传送说明", "https://world2.wanmei.com/infor/20100816/54303.shtml", "official_documentation", "对话登记传送点、黄绿点、目的地费用、新手城。", "不写未经验证的各地直达链路。"),
    reference("flight", "国服双人行动说明", "https://world2.wanmei.com/info/characteristic/fly.shtml", "official_documentation", "同意后可携手双飞或同乘；其他职业限制按界面。", "不要求角色条件外可直接互动。"),
    reference("day", "官网昼夜交替", "https://world2.wanmei.com/info/characteristic/daynight.shtml", "official_documentation", "山、海、薄雾、傍晚河边等场景随昼夜变化。", "只取虚构世界的游玩和观景。"),
    reference("mount", "国服宠物骑乘与坐骑", "https://world2.wanmei.com/info/pet/index.shtml", "official_documentation", "狮王、熊猫和跑图。", "不涉及真实驯养方法。"),
    reference("pet", "国服妖精早期任务", "https://world2.wanmei.com/info/task/spirit.shtml", "official_documentation", "万化城狐雪的虚构宠物蛋奖、养育、宠物背包选做。", "只问物件和 UI，不复述抓捕手段。"),
    reference("craft", "完美世界官网生产和生活技能", "https://world2.wanmei.com/info/produce/index.shtml", "official_documentation", "裁缝、巧匠、饰品、飞行器精通、烟花和时装。", "不写现实生产手法及武器。"),
    reference("human", "国服人族新手任务", "https://world2.wanmei.com/info/task/people.shtml", "official_documentation", "剑仙城、四方寨、人族支线，往昔之笛、拜长老。", "避免史实等外部延展。"),
    reference("plume", "国服羽族新手任务", "https://world2.wanmei.com/info/task/plume.shtml", "official_documentation", "积羽城、南柯寨、羽毅的文稿、凌翼欠款和翔芸寻兄。", "不含故事以外的敏感虚构操作。"),
    reference("mend", "普通服修真任务资料", "https://world2.wanmei.com/info/task/mend.shtml", "official_documentation", "祖龙城夏风、拜访长老、新技能与等级归属。", "不触及真实策略。"),
    reference("dragon", "国服寻龙任务与龙令", "https://world2.wanmei.com/info/task/dragon.shtml", "official_documentation", "寻龙任务、材料来源、龙令兑换与如意麒麟等固定样式。", "不复述数值，各版本用国服。"),
    reference("team", "国服首次组队资料", "https://world2.wanmei.com/infor/20100816/54280.shtml", "official_documentation", "组队、左侧队员信息条、邀请或独自行动。", "只使用游戏内社交。"),
    reference("friend", "国服好友列表", "https://world2.wanmei.com/infor/20100816/54282.shtml", "official_documentation", "在线状态、分组、聊天入口。", "不涉及登录及帐号管理。"),
]


SLOTS = [
    ("第一位角色怎么选", "根据具体捏脸控件与角色的不同吸引力取舍。", [
        ("新建角色可以先用预设，也能转着看脸。你准备怎么建？", "profile",
         [("从预设里挑满意的，早点进去", "f"), ("把角色转几圈，调到满意再进", "i")]),
        ("第一回建角色，在羽灵和妖精间犹豫。你先玩谁？", "race pet",
         [("玩羽灵，先看看羽族怎么飞", "w"), ("玩妖精，想弄懂宠物背包", "b")]),
        ("普通服有多种族，你是进老职业还是试没见过的？", "race newrace profile",
         [("先建法师，从剑仙城开局", "t"), ("挑炎族或墨族，先看不熟的外观", "r")]),
    ]),
    ("出城要走哪一段", "验证开传送、看位置、体会地图的不同目标。", [
        ("从剑仙城出来，要去四方寨。你准备怎么找路？", "human map",
         [("先在地图上设追踪点", "y"), ("顺着路走，边走边认地方", "w")]),
        ("第一次到了新驿站，熟悉的地标就在前面。你会先做什么？", "port map",
         [("跟驿站的人说话，把传送点开了", "q"), ("先去看那个地标，等会回来开", "w")]),
        ("驿站图上有两处能去，鼠标放上去还能看费用。你先怎么选？", "port",
         [("把费用看一遍，选合适的", "y"), ("直接挑我这趟想去的地方", "g")]),
    ]),
    ("新手城手头两件事", "基于开局普通职业的实际任务和后续选择。", [
        ("剑仙城长老请你听“往昔之笛”的事。城里还有别的任务，你先做哪个？", "human",
         [("先把往昔之笛的来由听明白", "s"), ("先把近处别的任务交一交", "q")]),
        ("在南柯寨，翔芸想找哥哥，你也能继续做镇里的事。先去哪？", "plume",
         [("陪翔芸找找哥哥的消息", "o"), ("先做当前已经接下的任务", "y")]),
        ("到了祖龙城，听说长老找你。你要怎么逛这趟城？", "mend port",
         [("先去找长老，接着看修真剧情", "g"), ("先开通驿站，顺路认认城里", "w")]),
    ]),
    ("刚能学东西先开哪页", "用常规属性、生产和基础成长衡量偏好。", [
        ("升一级能分点，体质和灵力都想加。你怎么安排？", "start",
         [("选一个属性先加几格", "i"), ("两边都分一点，先别偏太多", "y")]),
        ("人物刚到可以学新技能的等级，你准备先做什么？", "start race",
         [("去找职业教技能的人", "g"), ("先看看人物装备有没有得换", "p")]),
        ("能学一门生产技能，裁缝和巧匠都有。你今天先开哪项？", "craft",
         [("学裁缝，想自己配衣甲", "b"), ("学巧匠，想先做一件饰品", "a")]),
    ]),
    ("手里有材料怎么用", "用实际生产、寻龙和路线组织评价处理资源。", [
        ("裁缝和巧匠的菜单都能打开。今晚只想做一件，你挑哪个？", "craft",
         [("做一件换得上的护具", "q"), ("做想试样式的饰品", "i")]),
        ("寻龙任务缺一份材料。你会怎么补？", "dragon",
         [("和其他玩家收一份", "o"), ("自己再去找，顺便看看新地方", "w")]),
        ("已经有一些龙令，下次路过龙令使者。你打算怎么考虑兑换？", "dragon",
         [("先看有什么能换，挑眼下需要的", "f"), ("向如意麒麟这样的固定奖励慢慢攒", "c")]),
    ]),
    ("宠物和飞行的取舍", "在各自可换的初期和较后机制里选。", [
        ("万化城狐雪给妖精备了宠物蛋。你会选哪只伙伴？", "pet",
         [("先养幼凶狼", "r"), ("先养幼纹蝎，想看看成长过程", "i")]),
        ("宠物背包快放不下了，你会怎么安排下趟？", "pet",
         [("去问驯导员宠物包还能怎么扩", "y"), ("先继续带现在最喜欢的那只出门", "o")]),
        ("羽族刚能张翼，眼前也是段好认的地面路。你会怎么过？", "race map day",
         [("飞起来，从高处看看这片地形", "a"), ("贴着地面走，把路认清楚", "w")]),
    ]),
    ("要不要发邀请", "用双人活动、找队以及确切菜单组织。", [
        ("朋友和你都就在新手城。有段任务路要走，你先做什么？", "team map",
         [("发个组队邀请，边做边聊", "o"), ("自己先做一段，熟了再会合", "r")]),
        ("好友列表开始变长，名字有亮有暗。你现在会怎么处理？", "friend",
         [("把常一块玩的朋友放进一个组", "y"), ("点亮着的名字，看看谁今天想聊", "o")]),
        ("有好友应了携手双飞，远处天色也在变。你这趟想怎么安排？", "flight day",
         [("一起在天上看看风景", "a"), ("先一起赶到今天说好的地方", "q")]),
    ]),
    ("行程末尾多留哪一步", "用昼夜地图、帮派工具与早期选择衡量进度。", [
        ("傍晚到了河边，下一件任务还没交。你怎么收尾？", "day map",
         [("先看看太阳落下去的这段", "a"), ("先去把任务交了，再看时间", "g")]),
        ("帮派仓库里目标材料是整组的，你又有取用权限。你怎么拿？", "live",
         [("拆少量，先补自己刚好缺的", "y"), ("先不拿，去确认这摞是谁留的", "o")]),
        ("帮主点开帮派图标设定，看到两种显示方式。你会怎么选？", "live",
         [("试一个客户端的新图样", "i"), ("沿用大家已经认熟的图标", "o")]),
    ]),
    ("最记得的地方", "回顾国服可较早走出的城、天空和傍晚。", [
        ("想起第一次离开新手城，先出现在脑子里的是啥？", "port map human plume",
         [("驿站图第一次连起两个地方", "g"), ("路上碰到从没见过的山和河", "w")]),
        ("第一次从高处看完美大陆，哪部分更让你记得？", "race day",
         [("羽翼展开后视野一下变远", "a"), ("从空里终于看清自己走过的路", "p")]),
        ("还记得刚认识一个驿站时，你觉得最有意思的是哪里？", "port",
         [("地图上一条条连起来的路线", "w"), ("来过的地方以后能传回去", "y")]),
    ]),
    ("玩过的职业印象", "问可替换的职业创建、成长和搭配经历。", [
        ("回想最早捏脸的那个角色，你还喜欢哪部分？", "profile",
         [("从一个预设开始一点点改", "i"), ("现在还认得自己定好的样子", "r")]),
        ("想起最早一回加点，哪件事让你更有印象？", "start",
         [("第一次自己决定体质和灵力怎么配", "b"), ("升级后发现又能去学一项技能", "g")]),
        ("想起养第一只妖精宠物，你先想到什么？", "pet race",
         [("在万化城挑出第一颗宠物蛋", "c"), ("后来一直带那只熟伙伴跑图", "o")]),
    ]),
    ("还记得哪段任务", "用三类可相互替换的初期任务考察故事和走图。", [
        ("人族开局时更难忘哪件事？", "human",
         [("听剑仙城“往昔之笛”的故事", "s"), ("沿着剑仙城外的路走到四方寨", "w")]),
        ("如果从羽族任务挑一段再看，你更想看什么？", "plume",
         [("羽毅请你把文稿带往别的城", "w"), ("翔芸打听哥哥为什么没回来", "o")]),
        ("玩到祖龙城的长老那段，你印象里哪部分更深？", "mend port",
         [("明白修真为什么还得接着做", "s"), ("到了大城又开出可以传送的地方", "g")]),
    ]),
    ("最留得住的一件小事", "用实际制作、好友陪伴与坐骑回忆慢下来的时刻。", [
        ("想起自己第一次做生产，你还记得哪一点？", "craft",
         [("在裁缝页做出一件能穿的", "b"), ("到巧匠那做好自己的第一件饰品", "c")]),
        ("你可能和好友一同走过不少路。先想起哪个片段？", "team flight friend",
         [("刚组队时左边多了个熟悉的名字", "o"), ("携手双飞时底下地图慢慢过去", "a")]),
        ("你后来最愿意回来体验什么？", "day mount map",
         [("骑坐骑沿一条老路慢慢转", "h"), ("飞到海边，看一会儿白天变成夜晚", "a")]),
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
            'interpretation_boundary': "只问国服普通服的角色、任务、飞行、世界、生产、收集和社交界面。无跨端或其他同名应用的内容。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.perfect-world", "完美世界", ["perfect-world"],
    "完美世界游戏《完美世界》国服原生 Windows 端游 · 普通服。按 world2.wanmei.com 官方下载、普通服仍运营及 2026-11-26 客户端公告核对。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("完美世界国服普通服独立 Windows 客户端。题包沿用目录种子的稳定 ID perfect-world。",
           "以普通服常设体验为范围。只在官方明确双服共用时使用相同功能，不用仅经典服的后续活动，不把国际版、手游当同一个实体。",
           "可用新建角色、主城、任务、传送、资料和用料作为后段或职业专属问题的替代。",),
)]
