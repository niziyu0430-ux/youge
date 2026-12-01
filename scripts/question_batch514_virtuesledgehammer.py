"""美德与重锤 Steam Windows 叙事题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'VIRTUE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam 简体中文 Windows 正式版",
           "https://store.steampowered.com/app/3743260/Virtue_and_a_Sledgehammer/?l=schinese",
           "2026-10-27 正式发布，讲述主角回到山中老家遇到数字化旧邻居，通过探索触发家庭回忆和互动小说段落。",
           "区分早期试玩、独立互动序章和其他游戏。"),
    source("PUB", "Devolver Digital 创作者页",
           "https://influencers.devolverdigital.com/virtue-and-a-sledgehammer",
           "Windows PC，山林、故乡、数字邻居、过去的温暖和痛苦、电影式对白。",
           "不照搬宣传口号或将虚构体验当建议。"),
    source("PATCH", "开发者 Steam 正式发行及 1.0.1 记录",
           "https://steamcommunity.com/app/3743260/",
           "官方确认红碎片计数、玻璃宫、结局、穿插段背景音乐和对白提示。",
           "不猜测每人必有的隐藏片段，序章另作。"),
    source("MEM", "记者亲玩正式版的碎片与选择记述",
           "https://devplaymedia.com/2026/11/04/virtue-and-a-sledgehammer-review-a-homecoming-best-handled-with-a-hammer/",
           "短回忆经红碎片累积，满十进入可选较长回忆的空间，部分触发默认对白，部分可选如何回应。可绕看房间再前往目的地。",
           "仅取记忆、文字、电影式叙事和直观探索。不采用其关于破拆、伤害或输入的细节。", "firsthand"),
    source("MAKER", "RTVE 对制作人关于正式版的采访",
           "https://www.rtve.es/noticias/20261107/virtue-sledgehammer-fabula-humanista-tiempos-ia-videojuego/17298451.shtml",
           "制作人称先走村中，再到学校、墓园等不同光照区域；音乐人 fingerspit；回忆打散出现，逐步联系主角、姐姐及母亲。",
           "不外推玩家自身家庭关系；不分配给超出作品内容的现实投射。"),
    source("FILM", "记者亲玩正式版的简中图与对白",
           "https://cutscene.fr/jeu-video/tests/virtue-and-a-sledgehammer/",
           "截图确认妮娜站在蕨叶边问主角怎么看自己并出现多选项；罗莎莉奥在长椅另一处问你爱我吗。",
           "只用人物关系、语气和视觉。", "firsthand"),
    source("TOWN", "官方青绿色雾中的教堂外",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3743260/334ac945ef980274801224b23cd67a665f197044/ss_334ac945ef980274801224b23cd67a665f197044.1920x1080.jpg?t=1793197089",
           "低多边形角色、发绿的教堂圆窗和林间灯。",
           "只有视觉与地标，不判断真实建筑或前往路线。"),
    source("CHOICE", "官方妹妹与妮娜对话选择图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3743260/0308da4242ff720d49590949136e9da99b52d612/ss_0308da4242ff720d49590949136e9da99b52d612.1920x1080.jpg?t=1793197089",
           "妮娜抛出对自己的评价问题，出现多项回答，最后一项直指性格。",
           "不引用身体选项，以玩笑或直说性格概括语气。"),
    source("RED", "官方红色场景中两人并坐",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3743260/7d3797a7cacab0d4f808cbe27887239205a3e928/ss_7d3797a7cacab0d4f808cbe27887239205a3e928.1920x1080.jpg?t=1793197089",
           "两人坐在一处，背景红黑、妮娜的文字开在上方。",
           "只问画面和对白，没声称可控坐姿、回放或分支。"),
    source("BARK", "官方数字身份对白画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3743260/cc6da0455999bf61eaea100eb4426970d7a853f5/ss_cc6da0455999bf61eaea100eb4426970d7a853f5.1920x1080.jpg?t=1793197089",
           "草地上的机械角色有字幕，谈数字信号和身体的关系。",
           "用于阅读与虚构解释，不论现实技术。"),
    source("COLD", "官方冷色旧机房截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3743260/0e9817f2092de661ed01c89f004842c4ddab71a5/ss_0e9817f2092de661ed01c89f004842c4ddab71a5.1920x1080.jpg?t=1793197089",
           "第三人称画面中可看到白色旧式显示器、货架、蓝色光和屏幕头机器人。",
           "不含设备操作、入侵、破坏或现实模仿。"),
    source("BENCH", "官方长椅上的罗莎莉奥对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3743260/b84cb744a8b9b9110a563544711ae791b848087f/ss_b84cb744a8b9b9110a563544711ae791b848087f.1920x1080.jpg?t=1793197089",
           "林间长椅上两台屏幕头机器人，一个名为罗莎莉奥，发问像日常关系话语。",
           "只问视听、停留、情节理解。"),
]


GROUPS = [
    ("回到故乡先怎么走", "决定顺着可见进度走还是观察路边信息", [
        ("绿色圆窗前", "教堂圆窗在青雾里发亮。进下一处前，你想做什么？",
         [("沿外面多走几步，看看附近的灯和树", "w"), ("从眼前能走的路继续，想看回乡之后的事", "q")], "TOWN MEM"),
        ("村里出现闪红光", "村路前面有个红光提示，旁边还有小屋。你先去哪？",
         [("先走亮着提示的方向，把这段接上", "q"), ("先看看小屋这边，有没有遗漏的回忆", "w")], "MEM PC"),
        ("旧机房开着", "蓝光机房里有老显示器，回村的路也看得见。你先怎么逛？",
         [("进房间，多看一眼货架和屏幕头", "w"), ("略过这些摆设，接着走当前路线", "q")], "COLD MEM"),
    ]),
    ("红碎片之后怎么停", "选择收集记忆线索或继续村镇探索", [
        ("第一块红碎片亮起", "第一次看见红碎片闪回一小幕，你接下来想干什么？",
         [("在眼前区域多看看，有没有剩的碎片", "c"), ("继续回乡这段，等主要故事把场面接上", "s")], "PATCH MEM"),
        ("离下一段回忆不远", "红碎片计数快满了，前面还可继续走。你怎么选？",
         [("先留在附近看一圈，想凑出一段回忆", "c"), ("先进入眼前场景，再遇到红色的就拿", "q")], "PATCH MEM"),
        ("记起不在这一带", "刚刚的一小幕回忆发生在别处，你此刻怎么做？",
         [("停一下，想想这和已经读过的家里事有没关系", "s"), ("把短画面先记着，继续去看这个镇子", "w")], "MEM MAKER"),
    ]),
    ("长回忆怎么挑", "在回忆空间或散落线索中挑人物与故事", [
        ("玻璃宫里有几样标记", "进玻璃宫后可以挑较长的回忆。你会先选哪种？",
         [("先选看起来跟已经知道的家里事有关的", "s"), ("挑最没把握的一个，想看看会发生什么", "w")], "PATCH MEM"),
        ("回忆看完回到镇子", "刚看完一段长回忆，回到镇里。你先干什么？",
         [("留下来想一想，它对前面的人物有什么解释", "s"), ("多逛两间房，看看有没有别的回忆入口", "c")], "MEM PC"),
        ("先见一段短画面", "刚收的一段回忆很短，也没交代完整。你怎么接着玩？",
         [("先记下是谁，再去看当下主线有没有提到", "s"), ("沿近处再逛一圈，找这小块以外的线索", "w")], "MEM MAKER"),
    ]),
    ("角色开口以后", "选择多种实际语气与关系线索", [
        ("妮娜让你评价她", "树林里的妮娜让普拉特尔说说对她的看法。你会点哪种回答？",
         [("选句带玩笑的，先让这话没那么沉", "r"), ("直接说自己怎么看她的性格", "s")], "CHOICE FILM"),
        ("等妮娜下一句", "红色回忆里，两姐妹坐在一起。妮娜说完一句，你接着看什么？",
         [("跟着对白，想听她怎么把话说下去", "s"), ("留意两个人坐在一起时各是什么表情", "a")], "RED MAKER"),
        ("回想别人的口气", "进了一段能挑回答的回忆，两个说法都能接得上。你按什么选？",
         [("选自己第一反应会说的话", "r"), ("想想普拉特尔当时的处境再选", "p")], "MEM PC"),
    ]),
    ("数字邻居说话时", "听片言、看场景或继续已确认主线", [
        ("两台机器坐长椅", "林中长椅上，罗莎莉奥和另一台机器人正聊天。你打算怎么经过？",
         [("先停一停，听他们把话说完", "s"), ("先看看林里还有什么，留这句作背景", "w")], "BENCH MEM"),
        ("机器说起自己的身体", "一段字幕提到电信号与身体。你先留意什么？",
         [("读清这句，琢磨说话的人怎么看自己", "s"), ("看角色动作和光色，先跟完这幕", "a")], "BARK PUB"),
        ("镇上别处传来对白", "走过旧住房时，附近的居民突然说话。你会怎样？",
         [("过去一点，听清谈的是谁", "s"), ("先顺着现在这段走，带着这句话接着看", "q")], "PC PATCH MEM"),
    ]),
    ("把短空档留给哪里", "典型小格局里在可探索侧景与流畅推进之间取舍", [
        ("村里看完一处", "回乡刚看完一间屋，今天只剩几分钟。你怎么收尾？",
         [("多走走村子附近，看有没有小段漏掉", "w"), ("把还在进行的那段故事接上", "q")], "MAKER MEM"),
        ("回到一扇熟门旁", "在村子里又绕回熟悉的一侧，你打算怎么找下一步？",
         [("借刚见过的建筑轮廓确认自己在哪", "navigation_information_review"), ("去看没检查过的门边，试着发现另一条线索", "w")], "TOWN MEM"),
        ("明暗交替的间隔", "刚从一段屋里的低光走到户外，你怎么接着玩？",
         [("留一点时间感受音色和光线怎么变", "a"), ("走到下一段剧情，再决定停不停", "q")], "COLD TOWN MAKER PATCH"),
    ]),
    ("红画面和当下两条线", "在系统剪接中跟人物或画面", [
        ("短回忆和村子之间", "回忆结束，画面切回小镇。你想先把这段怎么接起来？",
         [("先在眼前找一找，有没有刚才出现的物件或地方", "w"), ("继续沿当前主线走，看下一次会听到谁", "s")], "MEM MAKER PC"),
        ("几次小闪回挨着出现", "短回忆连着出现，你更想把哪个当线索？",
         [("先把共同出现的家人认清", "s"), ("对照颜色和地点，区分哪一段是哪一段", "f")], "PATCH MEM MAKER"),
        ("才刚弄清一点关系", "一段叙事结束，还没见过完整的家庭往事。你想怎么继续？",
         [("把回忆里的疑问先带到主线里", "s"), ("花几分钟寻找能选择的旁段", "c")], "MEM PC"),
    ]),
    ("看村中的两个去处", "使用已确证地标、光线和线索做场景选择", [
        ("走到学校附近", "已经走出村中主路，来到和村里光线不一样的学校。你先做什么？",
         [("看看这个地方有没有属于童年的小细节", "w"), ("先跟着当前叙事走，等进到下一处", "q")], "MAKER MEM"),
        ("林边的小道", "回乡途中，林边灯和画面里的人都看得见。你要先望哪边？",
         [("靠近灯照着的景物，看看和镇里哪里不同", "a"), ("先看看有人在场的地方有没有可听的话", "s")], "TOWN BENCH MEM"),
        ("角色身后是货架", "冷蓝的房间里站着一台屏幕头机器人。你想先认识什么？",
         [("看看它是怎么被画成那样的", "a"), ("听这一带的声音和对白，想知道它在做什么", "s")], "COLD PATCH MEM"),
    ]),
    ("回乡的颜色", "回顾明确游戏色彩、构图和生活反差", [
        ("绿色教堂和红色世界", "想起教堂和红色回忆两种画面，什么先跳出来？",
         [("青雾里的圆窗和树林", "a"), ("红画面里熟悉的两姐妹又坐在一起", "s")], "TOWN RED"),
        ("机器头与老显示器", "想起旧机房，你记更久的是哪样？",
         [("老机器一排排摆好，还有冷蓝光", "a"), ("里面那些像旧居民的屏幕头", "r")], "COLD PC"),
        ("第一次见镇子的晚上", "回看家乡的场景，你更喜欢什么细节？",
         [("在建筑和院子里走，像一点点认回旧地", "w"), ("灯光和阴影把山里的路分得很清楚", "a")], "PC TOWN MAKER"),
    ]),
    ("一格回忆留下什么", "回顾记忆给人物或结构增加的实际感受", [
        ("红碎片计数后", "攒到一段长回忆时，你主要在意哪点？",
         [("把零碎的家事连上了一点", "s"), ("收集计数攒满终于能开一处", "c")], "PATCH MEM"),
        ("一段以前没选到的回忆", "试过另一个有关家里的回忆，哪里让你最有印象？",
         [("原来之前看法漏了家人的一面", "s"), ("红碎片给我机会去看旁边的故事", "w")], "MEM MAKER"),
        ("过去与现在靠什么连起来", "走过两种光线的场景，回头更容易想起什么？",
         [("一瞬间的光线变化，好像忽然回到另一天", "a"), ("同一个人过去和现在说话的差别", "s")], "PC RED MAKER"),
    ]),
    ("人和机器那一刻", "回顾家庭、邻居身份及表演的感受", [
        ("长椅上问感情", "想起罗莎莉奥说话的那一幕，你比较记得什么？",
         [("两台机器也像老邻居那样坐下来聊天", "r"), ("树叶、长椅和栏杆把画面搭得像一张照片", "a")], "BENCH"),
        ("听完那个数字说法", "有人说数字信号就是自己。这段过后你最想起什么？",
         [("角色为什么能这样理解活着", "s"), ("低角度看到那副日常活动的机器身躯", "a")], "BARK PUB"),
        ("妮娜问到你身上", "回忆里有些对白让你选回答，哪点最留得住？",
         [("当时我想让普拉特尔怎么说", "r"), ("她们彼此是怎样问、怎样听的", "s")], "CHOICE FILM MEM"),
    ]),
    ("还愿意回来完成什么", "回想地图、音乐与叙事投入", [
        ("有一间没走过的小屋", "回想哪点最容易让你再回这座山城？",
         [("几间没看过的屋和没走过的小路", "w"), ("希望再听懂几个熟人的对白", "s")], "MEM PC"),
        ("某段音乐接上了画面", "想起城里的一段插曲或转场，你为什么记得？",
         [("背景声一下把镇上的气氛改了", "a"), ("那段就像替一个人物把想说的话说完", "s")], "MAKER PATCH RED"),
        ("最终想多留一会儿", "玩过一阵想停下来时，哪件事让你愿意多留一会儿？",
         [("还想认出周围有没有落下一段回忆", "c"), ("还想跟普拉特尔走到眼下故事的下一处", "q")], "PC MEM"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'VIRTUES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'VIRTUE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只谈虚构的故事、画面、听感及按选项回应的偏好。没有现实毁坏、针对别人或自我伤害做法。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="virtuesledgehammersteam", title="美德与重锤", game_ids=["steam-3743260"],
    scope="Deconstructeam 与 Selkie Harbour 的 Steam App 3743260 2026-10-27 Windows 简中单机本体及实装修补，围绕普拉特尔回乡时的探索、回忆和对白。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "正作 Virtue and a Sledgehammer 与独立试玩和网页 Virtue: Prologue 分开。红碎片和玻璃宫由官方更新与首次通关文章交叉支持；题目未把其他碎片显示颜色当规则固定下来。",
        "未玩到近结局仍可按村中走动、红碎片、已有对白和常见静态场景换答。",
    ],
    modes=[dict(id='default', label="美德与重锤 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
