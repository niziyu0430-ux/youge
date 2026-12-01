from question_authoring import SIGNALS, pack


PREFIX = "ME3ORIGINAL"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("PC", "EA Steam 原版 N7 商品页", "https://store.steampowered.com/app/1238020?l=tchinese", "official_store", "独立商品、2012 原版 DLC 套装、系统、单机功能与购买入口。", "有官方繁中商品名但无官方简中游戏文本。"),
    reference("EA", "EA PC 原版当前商品说明", "https://www.ea.com/games/mass-effect/mass-effect-3", "official_store", "2012 游戏与 DLC、各 PC 平台、EA 账户与登录。", "不从此页推断实时联机状态。"),
    reference("MAN", "EA 《质量效应3》原版 Windows 使用手册", "https://eaassets-a.akamaihd.net/eahelp/manuals/mass-effect-3-manuals_PC.pdf", "official_docs", "开局模式、履历、导入、星图银河/星团/星系三视图、任务日志、百科、显示与点数规则。", "只引用单人游戏菜单与虚构叙事。"),
    reference("PLAY", "Nightsolo 原版 PC 单人流程实录", "https://www.nightsolo.net/games/masseffect3/walkthrough.html", "firsthand_playthrough", "诺曼底舱室、模型鱼缸、医生选择、神堡、通讯、星图、兰诺克与终局前游戏状态。", "不同存档对话、人物及结局会分支，只在前提成立时提问。"),
    reference("BASE", "GameSpot 实玩原版主线与委托", "https://www.gamespot.com/articles/mass-effect-3-walkthrough/1100-6363951/", "firsthand_playthrough", "早期神堡停留、EDI、图岑卡、兰诺克、回船对话和前后可做委托。", "网页前言后补链接，正篇使用其名为 Mass Effect 3 的旧版流程。"),
    reference("CIT", "BioWare 神堡 DLC 公告", "https://blog.bioware.com/2013/02/21/mass-effect-3-citadel-reckoning-dlc-announced/", "official_material", "神堡追加故事、休假、公寓装饰、团聚。", "只引用单人《神堡》的已发布部分。"),
    reference("PARTY", "DanaDuchy 神堡聚会实际演出", "https://www.youtube.com/watch?v=9Rot8yRtwlE", "firsthand_playthrough", "选择聚会节奏、到场人员随存档变化、集体合影。", "使用单机聚会片段，不作人物全员可在场假设。"),
    reference("LEVI", "BioWare 制作人回顾《利维坦》", "https://blog.bioware.com/2012/08/29/from-the-desk-of-billy-buskell-creating-leviathan/", "official_material", "《利维坦》的原版发行与寻找银河深处谜团的设计。", "以实机核对布莱森的房间。"),
    reference("CLUES", "DanaDuchy 原版《利维坦》剧情实录", "https://www.youtube.com/watch?v=vC5WNB4T5Xs", "firsthand_playthrough", "布莱森处查文物、对话和星图选择，以及利维坦剧情转折。", "使用关卡中虚构物件和地图。"),
    reference("EXT", "BioWare Extended Cut PC 正式公告", "https://blog.bioware.com/2012/06/22/mass-effect-3-extended-cut-2/", "official_update", "2012 免费扩充结局，新增尾声与补充演出。", "仅涉及 N7 版本已收录的尾声。"),
    reference("OST", "EA Games Soundtrack 发布的原版配乐", "https://music.apple.com/us/album/mass-effect-3-original-soundtrack/1463125518", "official_material", "《Leaving Earth》《Mars》等第三作配乐列表。", "比较单人游玩印象，无需单买曲目。"),
    reference("BUILD", "SteamDB Windows 分发记录", "https://steamdb.info/app/1238020/depots/", "platform_record", "Windows 原版正式分支 Build 10351584。", "仅用于分发核对。"),
    reference("ZH", "游民星空本篇原版人物百科", "https://www.gamersky.com/handbook/201703/880761_6.shtml", "community_reference", "质量效应3、薛帕德、诺曼底、塔莉、桀斯、普洛仙等中文常用名。", "只用于称呼，不据此推断游戏语言。"),
]


SLOTS = [
    ("薛帕德开局菜单", "按角色连贯性、菜单选择和阅读节奏区别不同开局。", [
        ("重开原版第三作时，你更想沿用二代存档，还是从头建薛帕德？", "MAN",
         [("导入二代，让老队友记得以前的事", "s"), ("新建一位薛帕德，换个出身", "r")]),
        ("第一次进第三作，对话的回答可以亲自选。你会选哪个体验模式？", "MAN",
         [("选故事模式，慢慢挑对白", "s"), ("选角色扮演模式，保留平常的挑战", "t")]),
        ("联盟的人事复核页能回到前面修改。你会最后再看哪项？", "MAN",
         [("再看看薛帕德的过去怎么写", "r"), ("再把捏好的脸过一遍", "a")]),
    ]),
    ("诺曼底舱室与物件", "在船内实际能先做的个人布置和船员互动。", [
        ("诺曼底 SR-2 回航后，你走到舰长舱，鱼缸旁就能看船模。先做哪件？", "PLAY",
         [("喂鱼再出门", "h"), ("看看刚收来的模型摆在哪儿", "c")]),
        ("一回舰长舱就发现私人终端有邀请。你想先？", "PLAY",
         [("打开邀请，见见来找你的人", "o"), ("先放会儿舱里的音乐", "h")]),
        ("机库的 KEI-9 机械狗停下来了，附近又有船模。你会先？", "PC PLAY",
         [("朝机械狗打个招呼", "h"), ("翻翻机库里还漏了哪个船模", "c")]),
    ]),
    ("神堡的相遇与委托", "在神堡几个具体地点选择角色、短支线与推进。", [
        ("第一次在神堡医院见到老船医，你会请她回诺曼底，还是让她留下？", "PLAY",
         [("请查克沃斯回船，想继续与老搭档共事", "o"), ("让她留神堡，去问米歇尔愿不愿上船", "g")]),
        ("神堡理事会的会已经开完，詹姆斯还在附近。你会？", "PLAY",
         [("跟詹姆斯聊几句再回去", "o"), ("先回诺曼底接下一段", "q")]),
        ("在神堡拿到请求帮找阿莎丽雕像的委托。你接下来会？", "PLAY",
         [("开星图找雕像的星系", "w"), ("记在日志里，先跟眼前的主线", "s")]),
    ]),
    ("银河图和档案", "给飞行、扫描与页面阅读不同优先级。", [
        ("诺曼底星图刚开了几个新星系，你怎么选下一站？", "MAN PLAY",
         [("跟着当前任务标记走", "q"), ("挑个没去过的星系找信号", "w")]),
        ("星图扫到新情报，回船可以到莉亚拉那边用终端。你先去哪？", "MAN PLAY",
         [("去她办公室处理刚扫到的情报", "g"), ("留在星图，把附近别的星系也看一遍", "w")]),
        ("刚从火星回船，百科和任务日志都有东西看。你会先打开什么？", "MAN PLAY",
         [("翻百科，弄明白普洛仙是什么来历", "p"), ("查任务日志，看下一步去哪里", "q")]),
    ]),
    ("队友加入与相处", "用原版人物和实际到场条件明确选择。", [
        ("EDI 换了新身体，舰桥上又能找到她。你接着会？", "PLAY BASE",
         [("现在过去问她感觉怎么样", "o"), ("先回星图，等之后再聊", "q")]),
        ("在莉亚拉舱里，Glyph 介绍完办公室。你想先点哪个终端？", "PLAY",
         [("打开情报终端，看现在能选什么", "g"), ("翻影子经纪人留下的资料", "p")]),
        ("神堡酒吧里，小丑问起他和 EDI。你会怎么回应？", "PLAY",
         [("支持他试着和 EDI 交往", "h"), ("劝他先别继续往前走", "r")]),
    ]),
    ("兰诺克前后的决定", "以剧情阵营和伙伴谈话为取舍。", [
        ("兰诺克上可用劝和选项了。你会试着调停，还是支持塔莉的舰队？", "PLAY BASE",
         [("劝舰队停下来，争取两边共存", "o"), ("站塔莉这边，叫军团停下", "r")]),
        ("刚见到奎利代表，塔莉随后在诺曼底。你第一件事想做什么？", "PLAY",
         [("约塔莉来舰长舱，先叙叙旧", "o"), ("继续标记下一站，先跟奎利主线", "q")]),
        ("兰诺克告一段落，塔莉在工程舱。你想先听她怎么说，还是开星图？", "PLAY",
         [("下工程舱，听她聊聊刚发生的事", "s"), ("去星图，顺便补一处没去过的地方", "w")]),
    ]),
    ("随原版收录的附加故事", "番外里有明确可选的邀请、房间和线索。", [
        ("神堡公寓派对快开始了，Glyph 问想办什么样的。你选哪种？", "CIT PARTY",
         [("安静坐在一起，聊点老故事", "h"), ("热闹一点，让大家都玩起来", "o")]),
        ("在布莱森的房间查到几条线索，星图也能看了。你接下来先做什么？", "LEVI CLUES",
         [("先端详房间里的古怪文物", "w"), ("先看星图上已经排出来的线索", "p")]),
        ("神堡休假时，公寓能装修，也能出去逛。你会先选哪件？", "CIT",
         [("留在公寓，换一套顺眼的摆设", "a"), ("出门找熟面孔聊一聊", "o")]),
    ]),
    ("后期地图、邮件与随行伙伴", "在结束前按角色、相聚和开地图的节奏选择。", [
        ("主线要去塞伯鲁斯总部，进去就不能自由回神堡。你怎么排？", "PLAY",
         [("先把神堡还没结的委托跑完", "q"), ("现在出发，接着看收尾", "s")]),
        ("收到莉亚拉在神堡约见的邮件。诺曼底这趟你怎么排？", "PLAY",
         [("先去公共区找她", "o"), ("先在星图跑一个附近的委托", "g")]),
        ("回诺曼底见到装备柜，可以换薛帕德的便装。你先看什么？", "PLAY MAN",
         [("换套自己喜欢的衣服再出门", "a"), ("先开私人终端，看队友有没有留言", "o")]),
    ]),
    ("角色为何像老朋友", "比较可实际回忆的三种对话或角色关系。", [
        ("如果二代的盖拉斯回来了，你回想他在诺曼底上的出场，最想看什么？", "PLAY",
         [("船舱见面时两人那种熟络感", "o"), ("他明明回来了，还是待着不离开老地方", "h")]),
        ("塔莉和军团在兰诺克意见不合。那一段最让你在意什么？", "PLAY BASE",
         [("想到一路跟塔莉经历了什么", "r"), ("想知道军团为什么还相信共存", "p")]),
        ("回想伊甸主星遇到贾维克，什么让你想继续跟他聊？", "PC PLAY",
         [("居然有个普洛仙人能讲自己的过去", "s"), ("想听这个老古董怎么看如今的银河", "w")]),
    ]),
    ("第三作的画面、声音与节奏", "分别回想配乐、地景和最终演出。", [
        ("出发去火星前，薛帕德先告别地球。那一幕最抓住你的是什么？", "PLAY OST",
         [("《Leaving Earth》响起来的时候", "a"), ("诺曼底离开时，安德森决定留下", "s")]),
        ("如果在帕勒文的卫星见到了盖拉斯，你更愿意重看哪一幕？", "PLAY",
         [("抬头看见远处的帕勒文", "a"), ("重逢时盖拉斯从哪里出现", "o")]),
        ("玩过扩展结局后，你更想回看哪段？", "EXT PLAY",
         [("结尾做决定时与催化剂的对话", "p"), ("事后银河其他地方怎么样了", "s")]),
    ]),
    ("诺曼底内的小习惯", "回顾实际机制，区分搜集、造型、生活节奏。", [
        ("想起在诺曼底摆模型，你当时为什么会继续找下一艘？", "PLAY",
         [("想把舰长舱里空着的位置填满", "c"), ("想看看自己熟悉的飞船缩小后长什么样", "a")]),
        ("鱼缸里有鱼后，你更喜欢哪种照料习惯？", "PLAY",
         [("每次回船都亲自喂一遍", "h"), ("攒钱买自动喂鱼的虚拟助手", "y")]),
        ("第三作换便装时，你最愿意多试几套的理由是什么？", "PLAY MAN",
         [("想让那身打扮像自己的薛帕德", "r"), ("就想看看换完在舰长舱灯下好不好看", "a")]),
    ]),
    ("通关后还会记得的片段", "用现有的过场、选择和补完方式回顾。", [
        ("如果回到总部前的存档，你现在更想先补什么？", "PLAY EXT",
         [("去神堡见还有话没聊完的人", "o"), ("回星图找上次放着没看的地方", "w")]),
        ("利维坦一路查到最后，你更想重看哪个片段？", "LEVI CLUES",
         [("回布莱森房间，从头对一遍线索", "p"), ("重看到了海底之后才听到的故事", "s")]),
        ("回想神堡公寓的派对，你最想回看哪一段？", "CIT PARTY",
         [("最后大家站到一起拍照", "h"), ("有些人平时不说话，派对时却聊到一起", "o")]),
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
            'interpretation_boundary': "按薛帕德在原版第三作的游戏剧情、角色与探索偏好作答。已导入的存档和早先选择会改变可用选项。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.mass-effect-3-2012-n7", "质量效应3", ["steam-1238020"],
    "Steam《质量效应3》2012 原版 Windows N7 数字豪华版，public 10351584，包含 EA 当前商品明列的原版 DLC。题目适用于单人剧情。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 商店列《Mass Effect 3》N7 数字豪华版本体和此前 DLC，启动需 EA 账户与客户端。",
           "使用中文常见人名，查证标题与诺曼底、神堡、塔莉等常见称呼。",
           "只使用游戏内单人功能；附加剧情显式标明，三个替换中仍覆盖无需附加章节的主题。",),
)]
