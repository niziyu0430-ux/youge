"""Original Mass Effect 2 Windows campaign, Normandy, and companion dialogue.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'ME2OR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("steam", "Steam App 24980｜Mass Effect 2 (2010 Edition)",
           "https://store.steampowered.com/app/24980/",
           "原版产品身份与原商店入口。Steam 当期 API 与原版 PC 手册确认 Windows。",
           "本 App 历史 SKU 现已停止直接销售。"),
    source("delist", "SteamDB｜App 24980 历史状态",
           "https://steamdb.info/app/24980/",
           "原 App 退休，不再通过 Steam 商店单独购入。",
           "仅用于分辨旧 ID 和分发状态。"),
    source("cn", "EA 的 Epic 简体中文商店｜《质量效应 2》（2010 版）",
           "https://store.epicgames.com/p/mass-effect-2-digital-deluxe-edition-1427fe?lang=zh-CN",
           "EA 发行页用《质量效应 2》简体产品名称。",
           "使用官方中文用名，不把新分发版 DLC 或客户端要求写成旧 App 机制。"),
    source("newedition", "Steam App 2362420｜Mass Effect 2 (2010) Edition",
           "https://store.steampowered.com/app/2362420/",
           "另一个 Steam App 身份；EA 的同名当代发行页列出全部已发布 DLC。",
           "只作版本区分。"),
    source("menu", "EA 2010 年原版 PC 手册｜起始菜单、日志、对话",
           "https://cdn.akamai.steamstatic.com/steam/apps/24980/manuals/MASS2pcMANuseng_FINAL.pdf?t=1683045982#page=2",
           "角色建立与一代旧档导入、新角色更改外貌或职业、日志、Codex、对话轮和可选插话。",
           "原版 Windows 概念，无重制界面。"),
    source("ship", "EA 2010 年原版 PC 手册｜The Normandy",
           "https://eaassets-a.akamaihd.net/eahelp/manuals/mass-effect-2-manuals_PC.pdf#page=9",
           "舰长舱、宠物和装饰，游戏星图四层级、矿物、异常、原版终端、短信、舰员搭档档案、研究、凯莉及通讯室。",
           "用虚构界面和故事，避免终端谜题与现实类比。"),
    source("story", "GameSpot 原版发售期实机攻略｜Mass Effect 2",
           "https://www.gamespot.com/articles/mass-effect-2-walkthrough/1100-6252537/",
           "神堡鱼传言、欧米伽招募、伊利姆莉亚拉、塔莉听证及莫丁任务与结局分支的原作体验和截图。",
           "只用记录的对白、地图与叙事，不采用实录的战斗和技巧内容。", "firsthand"),
    source("tour", "发行前开发者演示实录｜Mass Effect 2 舰内",
           "https://www.dailymotion.com/video/xabhnvk",
           "01:29 模型，01:54 观赏鱼，06:36 星图与飞船外观，在原版公开演示的舰长舱和舰内。",
           "本体手册和同期游戏实录同时确认舰内收藏，演示并非其他 SKU 特性。", "firsthand"),
    source("mordin", "原版情节实录｜Mordin Performing Gilbert and Sullivan",
           "https://www.youtube.com/watch?v=bj0iJtgHOCI",
           "2010 年原版诺曼底莫丁对话与歌唱场景。",
           "仅用有这段对话的玩家回顾，不引用歌词。", "firsthand"),
    source("bioware", "BioWare 开发者博客｜Does This Unit Have a Soul?",
           "https://blog.bioware.com/2013/03/19/blog-does-this-unit-have-a-soul/",
           "归于二代的盖拉斯 Archangel、莫丁及军团为角色背景。",
           "作者还回顾其余作品，只采写明属于二代的见闻。"),
]


GROUPS = [
    ("接着谁的故事开档", "测连续扮演、新构想与开局偏好", [
        ("新谢泼德还是旧存档", "开《质量效应2》原版，一代旧档刚好还在。你怎么开？",
         [("导入旧档，接着过这个谢泼德的人生", "r"), ("新建一个，看看另一种开局", "i")], "menu"),
        ("旧档换脸", "导入一代之后，二代允许重做外貌。你会怎么选？",
         [("保持旧长相，还是那张熟悉的脸", "r"), ("利用重建调整造型，看看能改成什么样", "a")], "menu"),
        ("翻日志还是百科", "第一次打开游戏菜单，任务日志和百科都能看。你先点哪个？",
         [("日志，想确认下一步要去哪儿", "q"), ("百科，想弄懂这个世界有哪些势力", "w")], "menu"),
    ]),
    ("舰长舱的闲时间", "测外观、收藏、休息和推进", [
        ("船舱桌上的模型", "回诺曼底号，刚在商店看中一艘小模型。你会怎么安排？",
         [("带回舰长舱，想把船模慢慢收起来", "c"), ("留着以后买，今天赶着接下一段剧情", "q")], "tour"),
        ("鱼缸亮着", "做完任务回到舰长舱，鱼缸在亮。你准备先做什么？",
         [("停一下看看鱼，等会儿再去下一站", "h"), ("出门找队员，想聊聊刚才那件事", "r")], "tour"),
        ("外观面板试一套", "舰长舱能换谢泼德护甲外观。做下一件事前，你会怎么配？",
         [("把几件搭成顺眼的一套", "a"), ("先看现有护甲哪件适合自己的玩法", "b")], "ship"),
    ]),
    ("星图上还有什么", "比较离题探索、研究目标和路线安排", [
        ("星图上亮了异常", "离开中继器前，扫描发现了一处异常。你怎么选？",
         [("先查异常，看看会开出什么支线", "w"), ("照原计划前往日志上标的地点", "q")], "ship"),
        ("这一趟想找铂", "飞船实验室有项研究差一点铂。还没决定去哪，你会先干什么？",
         [("去星图找铂，把手头的研究做完", "y"), ("接着跑剧情，经过合适的星球再扫", "pace_flexible")], "ship"),
        ("切到星团这一层", "星团地图里还有没去过的星系。你会怎么排接下来的时间？",
         [("留点时间绕去看那些星系", "w"), ("只跑手上标好的几个目的地", "navigation_information_review")], "ship"),
    ]),
    ("先看谁在找你", "测日常 舰内交流和任务面板", [
        ("凯莉带来口信", "凯莉说有船员想找谢泼德，私人终端也来信了。你先找谁？",
         [("直接去见有话想说的船员", "r"), ("先看私人终端的新邮件", "management_status_review")], "ship"),
        ("舰内通讯室", "通讯室有一场等着开的全息谈话。你手头没有紧急任务，会先做什么？",
         [("先去通讯室，看看是谁找来", "q"), ("在船员舱多聊两句，再去听", "r")], "ship"),
        ("小队档案打开", "准备出发，终端能看招募档案和现有队员的资料。你先看哪边？",
         [("看新的档案，想了解还有谁会来", "w"), ("看已经上船的人，再安排接下来的事", "y")], "ship"),
    ]),
    ("说话之前愿意停多久", "选择发问、推进、及时回应", [
        ("对话轮里还能追问", "和队员聊到一半，轮盘还能展开更多话题。你会选哪种？",
         [("多问一句，想听清这段来历", "s"), ("选继续，保持这段对话的节奏", "pace_flexible")], "menu"),
        ("蓝色和红色的话", "一段谈话里两种说法都已经解锁。你更愿意怎么开口？",
         [("用蓝色说法，试着说服对方", "r"), ("用红色说法，把自己的态度讲清楚", "q")], "menu"),
        ("对话出现插话图标", "诺曼底上和人说话，屏幕跳出可插话的图标。你通常怎么做？",
         [("抓住机会开口，想让谢泼德现在表态", "r"), ("等对方说完，看看话会走到哪儿", "s")], "menu"),
    ]),
    ("被谁的事留在一个地方", "比较剧情与探索、支线管理", [
        ("在欧米伽接任务", "刚到欧米伽，莫丁和“大天使”都在招募档案里。你先找谁？",
         [("先找莫丁，想看看这个科学家是什么样", "s"), ("先找“大天使”，想知道这个称呼后面是谁", "w")], "story"),
        ("到了伊利姆", "接待的人提到莉亚拉给谢泼德安排好了。你会先做什么？",
         [("直接去见莉亚拉，想听她这些年怎么了", "s"), ("先在伊利姆逛一圈，看都有什么店", "w")], "story"),
        ("神堡鱼的传言", "神堡有人在打听议会区有没有鱼。你听到后怎么安排？",
         [("去找知道情况的人，弄清楚传闻", "p"), ("先接着做当前的主要任务", "q")], "story"),
    ]),
    ("有人等你决定", "用故事里真实取舍区分关系、好奇和推进", [
        ("塔莉的听证证据", "在塔莉的听证上，能拿出证据为她辩护，但她希望保住父亲的名声。你怎么选？",
         [("提交证据，让在场的人知道发生了什么", "q"), ("把证据留下，尊重塔莉的请求", "r")], "story"),
        ("听证开始前", "塔莉的听证里，可以和几位舰队成员单独聊。你会怎么做？",
         [("多问几个人，弄清他们各在意什么", "s"), ("先回塔莉身边，照着眼下的进度走", "r")], "story"),
        ("图岔卡的两件事", "在图岔卡，格朗特的成年礼和莫丁的个人任务都开了。你先做哪个？",
         [("先陪格朗特，看看他怎么找到自己的位置", "r"), ("先找莫丁谈谈他和以前同事的事", "s")], "story"),
    ]),
    ("研究项目和值得看的地方", "用舰上菜单、资源和成就旁支选择行动", [
        ("实验室刚开", "诺曼底的实验室可以用了。你第一次进去会先看什么？",
         [("翻研究清单，找自己想尝试的项目", "b"), ("先去和新来的莫丁聊聊", "r")], "ship"),
        ("终端上的升级页", "私人终端里能翻已获得的升级，也有还没看的邮件。你先做什么？",
         [("浏览升级列表，记下已经用上的项目", "management_status_review"), ("读新来的邮件，想知道谁找谢泼德", "s")], "ship"),
        ("花资源完成一个项目", "矿物终于够做一项研究。你打算怎么花？",
         [("先做早就选好的那项", "y"), ("先比较能做的几个，想试一个没用过的", "b")], "ship"),
    ]),
    ("回到船上最记得谁", "回顾表演、同伴塑造和虚构科技", [
        ("莫丁唱起来", "如果听过诺曼底实验室里莫丁突然唱歌，你最记得什么？",
         [("科学家也有这么放松的一面", "r"), ("那段独特的唱腔和节奏", "a")], "mordin"),
        ("大天使是谁", "得知欧米伽的“大天使”是盖拉斯时，哪个感觉更深？",
         [("好像又遇见一个已经认识很久的人", "r"), ("想知道他离开过去的身份后做过什么", "s")], "bioware"),
        ("和军团聊天", "想起第一次能和军团平静说话，你在意哪一点？",
         [("一台桀斯竟有这么鲜明的想法", "r"), ("想弄懂这群机器在宇宙故事里的位置", "s")], "bioware"),
    ]),
    ("在哪一处最愿意多待", "回顾舰内、神堡、通讯体验", [
        ("舰长舱的日常", "现在回想诺曼底号，舰长舱最容易让你想起什么？",
         [("自己慢慢放上去的那些装饰", "a"), ("每次跑完才回来的那个地方", "h")], "ship"),
        ("神堡商店一带", "回想第二作里的神堡，哪个画面更容易冒出来？",
         [("店与店之间走走看看，不知不觉绕很远", "w"), ("为了鱼的传言跑去问人的那段小故事", "s")], "story"),
        ("第一次用全息通讯", "想起诺曼底上第一次去通讯室，什么更让你有印象？",
         [("全息人物和房间的光线", "a"), ("船上又有了一个会改变接下来故事的约谈", "s")], "ship"),
    ]),
    ("选择之后印象留在什么地方", "回顾道德情节、船员回话和自己的选择", [
        ("回想塔莉听证", "塔莉听证结束后，你最留意什么？",
         [("她后来愿不愿意再谈刚才的选择", "r"), ("整个舰队怎么看这件事", "s")], "story"),
        ("全息星图的层级", "反复切换过星图的几个层级后，你更喜欢什么？",
         [("越切越近，能看到星球就在眼前", "a"), ("每到一处才知道有新的地方没去", "w")], "ship"),
        ("谢泼德的两种开局", "想起自己玩二代时的角色，你最喜欢哪部分？",
         [("旧档接进来还能延续以前的经历", "r"), ("从这作重新决定谢泼德的样子和路子", "i")], "menu"),
    ]),
    ("再开旧原版时第一件事", "回顾资料、未做任务和结尾叙事", [
        ("想补一项旧事", "如果回到原版存档补一段，你更愿意先找什么？",
         [("还没听过的某位船员的个人故事", "s"), ("星图上自己没扫出过的那个异常", "w")], "ship"),
        ("结局后记得的人", "回想结局过去之后，你更常回味哪件事？",
         [("有哪些船员的故事后来放下了或留下了悬念", "s"), ("自己一路怎么把不同的人带到同一艘船上", "r")], "story"),
        ("游戏里的银河百科", "再开存档时，如果有时间补百科，你更可能读什么？",
         [("自己很喜欢但没弄懂的角色背景", "s"), ("原来没注意到的星球和族群条目", "w")], "menu"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ME2ORS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'ME2OR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只用原版的角色剧情、诺曼底 SR-2、舰内菜单、虚构星图与经营研究。与另有 App 的 DLC 再发行版和传奇版的合集及画面功能分开。题面不要求 DLC、线上入口、实际战术或真实科学操作。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="masseffect2originalsteam", title="质量效应2（2010原版）", game_ids=["steam-24980"],
    scope="BioWare 2010 年《质量效应2》Steam Windows 原版 App 24980，按历史原生 PC 单人本体。原 App 已退出直接销售，以当时玩过的本体经历作答。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "EA 官方发行的 Epic 简中商店使用《质量效应 2》（2010 版），此处只取中文命名证据。2010 原版 PC 游戏未假定内置中文。",
        "Steam 原 App 24980 与 2362420 分发 ID 分开。后者通过 EA 的当代商品页注明包含全部既发 DLC，题中不把此权益套到旧原版。",
        "塔莉听证、莫丁任务与结尾题允许回忆剧情，只有游戏的道德和叙事取舍，无达成攻略。",
    ],
    modes=[dict(id='default', label="质量效应2（2010原版） · Steam Windows 2010 原版", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
