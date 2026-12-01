"""Dedicated scenes for BlameTech's Windows release of No Return.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'NORETURN_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("BASE", "Steam 简体中文本体产品页",
           "https://store.steampowered.com/app/1967220/No_Return/?l=schinese",
           "发行、Windows 单人本体、回家开场、虚掩房门、熟悉画像、脚步声、循环和碎片叙事",
           "BlameTech App 1967220 正式本体"),
    source("NEWS", "开发者发布与正式版修订",
           "https://steamcommunity.com/app/1967220/announcements/",
           "2024-08-02 正式发行，后续修订第六段浴室、第七段冰箱相关的卡死，降低闪烁、提高一定场景亮度，修复符类道具选择",
           "仅用已可玩的场景与功能，无早期调试菜单"),
    source("PLAY", "Z online 发布后 Windows 逐章实玩",
           "https://palygamer.com/no-return-clearance/",
           "自制实录对应家、公司、以前的家和后段真相章节，实玩剪辑标注用于核准场景顺序",
           "2024-08-04 Windows 正式版；只用其录像对应地点，不采信未经证实的真实改编推测", "firsthand"),
    source("AUDIO", "BlameTech 正式商店宣传和动作录像",
           "https://store.steampowered.com/app/1967220?l=schinese",
           "正式视频和文字给出黑暗楼道、脚步声、窗棂、第一人称民俗解谜和画面变化",
           "只取明确的游戏美术和体验"),
    source("SUN", "有夕光的客厅图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1967220/ss_f0daf031ed61b8aa93602457fedcef752345552e.1920x1080.jpg?t=1728358366",
           "斜阳、窗、沙发、茶几和玻璃房门的同一场景",
           "Steam Windows 正式本体官方实机画面，按画面可见对象与空间取证"),
    source("UMBRELLA", "红伞入口图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1967220/ss_f0c1cb843cc599f0d36f6cb730817004a046516d.1920x1080.jpg?t=1728358366",
           "楼道的日光灯、半开门、红色悬伞及角落堆物",
           "Steam Windows 正式本体官方实机画面，按画面可见对象与空间取证"),
    source("REDROOM", "红光小房间图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1967220/ss_dd5900c55dd9033252ce8f563c08fa4d40a29b13.1920x1080.jpg?t=1728358366",
           "狭小空间内壁砖、墙画、烛光和台面",
           "Steam Windows 正式本体官方实机画面，按画面可见对象与空间取证"),
    source("TV", "旧电视与茶几图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1967220/ss_43598b20195d4e11c5779d803e08a29979727fe1.1920x1080.jpg?t=1728358366",
           "旧电视亮起，墙上悬挂日历、画框与圆钟，前有茶几报纸及一侧亮起的门",
           "Steam Windows 正式本体官方实机画面，按画面可见对象与空间取证"),
    source("STAIR", "贴墙走廊图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1967220/ss_d96404c400403ac7bace75994cdaa3dbadd59870.1920x1080.jpg?t=1728358366",
           "头顶灯、左侧住户门栏、沿墙管线及前方黑暗区域",
           "Steam Windows 正式本体官方实机画面，按画面可见对象与空间取证"),
    source("STORAGE", "旧居堆物房图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1967220/ss_4c3bc2ca4300192b3f4a7ecbfe607358023cea86.1920x1080.jpg?t=1728358366",
           "裸灯泡、封上的窗、木桌纸箱、床架与置物架",
           "Steam Windows 正式本体官方实机画面，按画面可见对象与空间取证"),
    source("TABLE", "有彩边的供桌画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1967220/ss_7ba855f6a20edb088e73120c34da2840419fe8eb.1920x1080.jpg?t=1728358366",
           "民俗风格的桌面、成对烛光、几个盘子与墙上的装饰画",
           "Steam Windows 正式本体官方实机画面，按画面可见对象与空间取证"),
    source("REDHALL", "红灯下的变形走廊",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1967220/ss_d30e568083999a6590f457a92223821033c0dcff.1920x1080.jpg?t=1728358366",
           "红色灯光、两侧重复房门、视觉拉伸",
           "Steam Windows 正式本体官方实机画面，按画面可见对象与空间取证"),
    source("OUTLINE", "线条化的房门画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1967220/ss_4d729b45ea9280eb3d58774d2693c33b461f0ead.1920x1080.jpg?t=1728358366",
           "变形时可辨门框、墙框和置物位置",
           "Steam Windows 正式本体官方实机画面，按画面可见对象与空间取证"),
]


GROUPS = [
    ("回家路上", "观察是否有变化或直接进屋", [
        ("第一段楼道", "刚回到楼道，熟悉的屋门虚掩着。你先做什么？",
         [("走到门边看看屋里", "q"), ("把门口和墙上看一遍", "p")], "BASE"),
        ("灯下的楼道", "一侧是住户铁栏，前方的楼道没开灯。你会先往哪里看？",
         [("看看铁栏后有没有动静", "p"), ("顺着楼道望过去", "w")], "STAIR"),
        ("门上的玻璃", "客厅亮着，玻璃门把屋里隔开了。你先看哪边？",
         [("透过门玻璃看另一侧", "w"), ("进到客厅看看窗边", "q")], "SUN"),
    ]),
    ("找房里的线索", "对实际可见的不同对象安排搜索顺序", [
        ("阳光穿过客厅", "进了有斜阳的客厅，窗台和茶几都能看清。你先找哪边？",
         [("去窗边看一眼", "w"), ("在茶几附近找线索", "p")], "SUN"),
        ("旧电视下的桌面", "旧电视泛着光，茶几上摊着东西。你先看哪里？",
         [("低头看茶几上放了什么", "p"), ("看电视和墙上那排东西", "w")], "TV"),
        ("裸灯泡下的房间", "旧屋里堆着纸箱，窗子还被木板封着。你会先看哪处？",
         [("看墙边的架子和纸箱", "c"), ("走近窗边，看之前发生过什么", "p")], "STORAGE"),
    ]),
    ("从重复画面找变化", "按视觉细节或行动找循环内的不同", [
        ("又见画像", "回到同一段过道，画像又出现了。你怎么判断这一圈有没有变化？",
         [("凑近看这回画像哪里不同", "p"), ("继续走，看看会到哪里", "w")], "BASE"),
        ("一模一样的房门", "又从熟悉的门出来，楼道像没变。你接下来会先做什么？",
         [("停下找个能记住的标记", "navigation_information_review"), ("先往前走，看尽头还通不通", "w")], "BASE"),
        ("灯把走廊照红", "整段楼道变红了。你会先认门，还是往前看？",
         [("辨认一下两侧是不是原来的门", "p"), ("朝走廊尽头走，看这回过不过得去", "q")], "REDHALL"),
    ]),
    ("物件要记哪些", "从墙面、声音或光线找可用于判断的细节", [
        ("电视上方的一排东西", "那台旧电视上方挂着日历、画框和钟。你打算先看哪两个？",
         [("日历和钟，看看有没有时间线索", "p"), ("画框和桌面，看看是谁留下的", "s")], "TV"),
        ("脚步跟了上来", "走在归家楼道里，背后响起脚步。你会？",
         [("停一停，听声音有没有变化", "p"), ("继续往亮一点的地方走", "q")], "AUDIO"),
        ("只剩线条的屋门", "门和画框都只剩下发亮的线。你先拿什么对位置？",
         [("拿门框当标记，对照原来的走向", "navigation_information_review"), ("先看有没有这次才出现的东西", "w")], "OUTLINE"),
    ]),
    ("中式谜题", "在游戏道具、规则与现场细节间选下一步", [
        ("供桌上的两边", "桌上有烛光、好几只盘子，墙上还有画。你先看什么？",
         [("看两边摆得一样不一样", "p"), ("抬头看墙上画了什么", "a")], "TABLE"),
        ("墙画下的红房间", "墙画下透着一团红光，近处还能看清砖纹。你先留意哪处？",
         [("看一眼墙画和下方台面", "p"), ("先把房间轮廓和出口找出来", "navigation_information_review")], "REDROOM"),
        ("已有符纸选项", "游戏让你选符纸了，手头的线索还没对上。你会？",
         [("回看刚才记住的图样", "p"), ("在可选符纸里先试一个有印象的", "i")], "NEWS"),
    ]),
    ("从家到公司", "根据地点变化决定先理解故事还是找下一条路", [
        ("公司一段开始", "游戏从家转到公司，你先把哪件事弄明白？",
         [("这里和家里那段怎么接上", "s"), ("下一步能从哪走", "navigation_information_review")], "PLAY"),
        ("回到以前的家", "场景回到以前的家，你会先看哪一层变化？",
         [("看看以前住在这里的人", "s"), ("对比这次和开头的摆设", "p")], "PLAY"),
        ("第一回从家里找线索", "起初只想回家，眼前的摆设却开始让你疑心。你会？",
         [("先看看家里的东西为什么眼熟", "s"), ("沿刚找到的路，看看下一段去哪", "q")], "BASE"),
    ]),
    ("视野与路线", "在实体物件和空间异常里主动选观察点", [
        ("红伞下面", "红伞悬在楼道那道门旁。你接下来会？",
         [("先站到伞下看门边的变化", "p"), ("从门口往里面看看", "w")], "UMBRELLA"),
        ("昏屋里的出口", "旧电视照着茶几，另一边还有一道亮着的门。你先去哪？",
         [("上前看看电视当前是什么画面", "a"), ("先过去看看门能通哪儿", "w")], "TV"),
        ("屋里那道日光", "窗边亮着，远侧柜子前却很暗。你会先走哪边？",
         [("沿亮处走，把房间的方向弄清楚", "navigation_information_review"), ("在暗一些的柜子边看看漏了什么", "w")], "SUN"),
    ]),
    ("留着疑点还是先走", "推进前主动核对或保留观察", [
        ("玻璃门的线条", "看过那次线条化的屋门后，熟悉的屋子又出现了。你先做什么？",
         [("再对一下门和旁边的画框在哪", "p"), ("先顺路走，等故事再给线索", "q")], "OUTLINE"),
        ("堆物房的一角", "在箱子和木架之间走了一遍，远处还有些东西没看清。你会？",
         [("绕过去看那一角有没有细节", "c"), ("先离开，把这间屋留在脑子里", "w")], "STORAGE"),
        ("暖色客厅和暗楼道", "从亮客厅出来，楼道比之前暗。你愿意再花点时间干什么？",
         [("回去看客厅有哪处刚才没注意", "c"), ("往前听听楼道有没有新的声音", "w")], "BASE"),
    ]),
    ("回忆故事从哪里懂", "回看真正让情节变清楚的瞬间", [
        ("家变得不对", "想起开头那次回家，你是从哪里觉得这家不对的？",
         [("原本熟悉的门和墙画发生变化", "p"), ("走进去以后就有种被家拒在外面的感觉", "r")], "BASE"),
        ("公司和以前的家", "走过公司和以前的家以后，哪段更让你想接起故事？",
         [("公司那段和家里的日常有何关系", "s"), ("以前的家为什么跟眼前的家差这么多", "p")], "PLAY"),
        ("多个记忆画面", "看完游戏里断断续续的记忆，你更在意什么？",
         [("想通几段记忆各在什么时候", "p"), ("弄明白家里的人是怎么相处的", "s")], "BASE"),
    ]),
    ("回忆声音或构图", "回想同场景下怎样感到不安", [
        ("日光走掉以后", "回想客厅窗边的斜阳，哪一点留得更久？",
         [("从玻璃透进来的那束光", "a"), ("屋子那么眼熟，自己却越来越不敢往前", "r")], "SUN"),
        ("脚步与窗棂", "想起那条归家的楼道，你先想起来什么？",
         [("跟得很近的脚步声", "a"), ("破窗棂和墙上的符号", "p")], "AUDIO"),
        ("红灯走廊", "回想楼道突然变成红色，哪一点更影响你？",
         [("两侧的门被拉变形了", "a"), ("原本自己还记得路，一下子就认不出了", "navigation_information_review")], "REDHALL"),
    ]),
    ("谜题之后留下什么", "回忆玩过的民俗道具和现场理解", [
        ("供桌的图和光", "看完那一段供桌，什么让你最有印象？",
         [("灯光把桌上的东西衬得很不真实", "a"), ("我挨个看桌面，想弄懂摆放的意思", "p")], "TABLE"),
        ("红光下的墙砖", "回想小屋里墙上有画像那段，你更记得什么？",
         [("看了几眼才认出画在什么位置", "p"), ("墙砖和烛光把房间压得很小", "a")], "REDROOM"),
        ("电视边的时间", "回想旧电视，还有墙上的钟和日历，你更容易想起什么？",
         [("整个房间像卡在过去", "s"), ("我先在脑子里记住的那件东西", "navigation_information_review")], "TV"),
    ]),
    ("重想一圈", "回想愿意再看与愿意理清的不同理由", [
        ("没留心的第一趟", "如果再从归家开头走一次，你想补哪件事？",
         [("留意曾以为一直没变的小地方", "p"), ("想想这时的人还以为家是什么样", "r")], "BASE"),
        ("变形后的屋子", "想起门只剩发光轮廓的那一刻，你愿意倒回去看什么？",
         [("那间屋子原来的样子", "a"), ("我当时是靠什么还认出了路", "navigation_information_review")], "OUTLINE"),
        ("那把红伞", "过了那道门之后，如果再见红伞，你最想接着看看什么？",
         [("伞跟屋里的故事有什么关系", "s"), ("我上次绕过的那一处细节", "w")], "UMBRELLA"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'NORETURNS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'NORETURN_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="题面围绕归家、旧居、公司、走廊变化、民俗风格谜题和虚构叙事。优先用开场可见情境作替题，不涉及真实事件、仿做有害行为或案情过程。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="noreturnsteam", title="无归", game_ids=["steam-1967220"],
    scope="BlameTech 正式发行的 Windows 单人本体，Steam 标注 2024 年 8 月 2 日，采用官方普通话和简中界面。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "英文为 No Return。Steam 1967220，与《梦魇：无归》及同名游戏区分。",
        "仅正式版。开发者在发行后改过部分光线与闪烁强度，问题按曾实际看见的场景。",
    ],
    modes=[dict(id='default', label="无归 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
