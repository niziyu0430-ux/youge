"""Advance Wars 1+2: Re-Boot Camp, Nintendo Switch remake collection."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'AWRC_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("ID", "Nintendo · Switch 正式合集与可支持语言",
           "https://www.nintendo.com/us/store/products/advance-wars-1-plus-2-re-boot-camp-switch/",
           "2023 年 4 月 21 日，WayForward 开发、任天堂发行；原生 Switch 一套重制版收录两套故事，官方语种不含中文。",
           "中文用库名及社区叫法，不当成官方界面文字。"),
    source("NAME", "Bangumi · 中文玩家命名旁证",
           "https://bangumi.tv/subject/339164",
           "中文用户页面与实际玩家用法包括《高级战争1+2》及 Re-Boot Camp，指向同一 Switch 合集。",
           "用作中文别名证据，不提供游戏机制或用户量估算。", "firsthand"),
    source("STORY", "Nintendo · 两个剧情入口与彩色人物",
           "https://www.nintendo.com/us/store/products/advance-wars-1-plus-2-re-boot-camp-switch/",
           "第一套由橙星与蓝月开篇；虚构世界包括绿地、金彗星，第二套 Black Hole Rising 围绕黑洞与斯特姆。角色部分公开 Andy、Max、Sami、Olaf、Grit、Sonja 等。",
           "使用剧情主题、角色造型与对话，不使用现实战术或设置。"),
    source("MODES", "Nintendo · 发售公告的 Story / War Room / Design Room",
           "https://www.nintendo.com/us/whatsnew/advance-wars-1-2-re-boot-camp-launch-announcement/",
           "两套故事，War Room 对电脑挑战、Design Room 制作地图、可用本地模式。",
           "不把线上或局域分享作为必需。"),
    source("UK", "Nintendo UK · 加速、重置回合和各类挑战",
           "https://www.nintendo.com/en-gb/Games/Nintendo-Switch-games/Advance-Wars-1-2-Re-Boot-Camp-1987406.html",
           "两套故事支持加速及重置回合，War Room 成绩得金币并有 S 评级；设计室可摆地图的山和水。",
           "不讨论真实方位运用或推荐现实路线；回合重置按当前回合。"),
    source("HACHI", "Nintendo · Hachi 商店的游戏内容",
           "https://www.nintendo.com/us/store/products/advance-wars-1-plus-2-re-boot-camp-switch/",
           "哈奇商店可用游戏进度解锁的物品包括额外角色、地图、音乐和插画。",
           "没有真实购物、价格、付费或付费章节问题。"),
    source("VERSUS", "Nintendo · 本地对战与规则页",
           "https://www.nintendo.com/us/store/products/advance-wars-1-plus-2-re-boot-camp-switch/",
           "原版单机 1–4 人；本地对战可选两个故事的已解锁角色，挑战地图与玩法规则可选。",
           "仅知道已解锁时才问角色，默认单人可避开；不假定线上仍在所有地区可用。"),
    source("GALLERY", "YoyoYoshi · Switch 重制版界面和解锁实录",
           "https://gamefaqs.gamespot.com/switch/323666-advance-wars-1-plus-2-re-boot-camp/faqs/80512",
           "当前重制版画廊显示已解锁音乐和收藏；哈奇金币来自 Campaign 和 War Room；该指南有 Switch 重制实录，每个模式和名单独立。",
           "不参考旧平台攻略的菜单和配色；未把个别成就算成固定版本奖励。", "firsthand"),
    source("ANIM", "Nintendo · 原版官方 Switch 演示",
           "https://www.youtube.com/watch?v=bIXU76SfYns",
           "Nintendo Direct 实机展示两个故事、新加的角色配音、角色和模式；原生重做对话与卡通演出。",
           "只用视频里可核查的已交付画面，不取预告内旧发售日。"),
    source("LOOK", "Switch 实测 · 素材与章节地图",
           "https://www.rpgfan.com/review/advance-wars-12-re-boot-camp-review/",
           "亲玩确认三维棋盘、二维角色头像、部分配音及关键剧情动画；配彩图由任天堂商店和官方展示交叉核对。",
           "不能推定全部文本有配音，不混最早 GBA 像素界面。", "firsthand"),
]


GROUPS = [
    ("先点哪个故事", "一盒两篇，故事切换和可重玩进度。", [
        ("橙星开场先往哪", "第一篇刚见过橙星和蓝月。你接着听两边的对话，还是回到故事页比较另一篇的开场？",
         [("接着往下，想知道安迪怎么卷进来的", "s"), ("先去看另一篇的入口，想认认两套图的区别", "w")], "STORY ID"),
        ("第一篇与黑洞崛起", "两篇都已经能进。今天你重玩第一篇开头，还是接着走《黑洞崛起》？",
         [("回第一篇，想重看橙星三人的初登场", "r"), ("去《黑洞崛起》，想看看斯特姆的故事接下去", "s")], "STORY ANIM"),
        ("故事页和独立挑战", "故事打到金彗星出场。你接着看这段，还是进 War Room 打一场独立挑战？",
         [("接着看，想认识这篇刚来的新人物", "s"), ("开挑战，今天想要一局打完就有成绩", "f")], "STORY MODES UK"),
    ]),
    ("这次想认识谁", "只观察角色、颜色和虚构故事。", [
        ("安迪与麦克斯", "挑战室的选人页里安迪和麦克斯都能选。你选哪位陪你玩一场？",
         [("安迪，喜欢他一说起机器就来劲", "r"), ("麦克斯，想看看他那个大块头在棋盘旁的反差", "a")], "STORY UK ANIM"),
        ("蓝月有两种脾气", "故事刚走到蓝月。再听几句时，你先留意奥拉夫，还是那个说话懒洋洋的格里特？",
         [("奥拉夫，想知道这段他怎么跟橙星说话", "s"), ("格里特，想多听两句他那种不紧不慢的语气", "r")], "STORY ANIM"),
        ("金彗星的父女", "看到金彗星的宽兵卫和索尼娅后，你先记住谁，方便接着听剧情？",
         [("宽兵卫，想看这么正经的人碰到女儿会怎样", "s"), ("索尼娅，觉得她在对话里的反应更让我想跟下去", "r")], "STORY ANIM"),
    ]),
    ("界面的节奏怎么调", "两篇故事的加速和当前回合重做。", [
        ("在新图加速吗", "进一张新地图后，你开加速接着走，还是按原速看第一次的画面变化？",
         [("开加速，今天想把这段连起来玩完", "pace_flexible"), ("留原速，想看清画面里的角色和小格", "a")], "UK LOOK"),
        ("刚在屏幕点错", "发现这回合点错了一格。你用重置回合修正，还是接着看看这局会变成什么样？",
         [("重置，想把刚才没看清的一步重新体验", "t"), ("继续，想看看这个失误会把这局带到哪", "i")], "UK"),
        ("看过的转场还留几秒吗", "重回以前通关的故事，你先按原节奏看一遍角色动画，还是用加速玩熟悉的棋盘段？",
         [("留原节奏，想重看当时没注意的表情", "a"), ("棋盘段加速，想今天多走一小段剧情", "pace_flexible")], "UK ANIM LOOK"),
    ]),
    ("挑战室看什么", "单人挑战、成绩记录与不同角色。", [
        ("一个新图或旧图追分", "War Room 还有没试的图，也有一关差一点拿 S。你先开哪张？",
         [("开新图，想先看看地图长什么样", "w"), ("重开差一点的关，想看最后能不能到 S", "k")], "MODES UK"),
        ("同一图换人吗", "War Room 的地图刚给出第一个评分。你再用原角色打一回，还是换个已解锁的角色试？",
         [("用原角色，好比较两局最后差多少", "f"), ("换角色，想看看这张图上的演出有何变化", "i")], "UK GALLERY"),
        ("金币和挑战进度", "刚打完一场挑战有了金币。你先留在挑战室看成绩，还是去哈奇店看看这点金币能换什么？",
         [("看成绩，想知道这次离心里的评级还有多远", "k"), ("去商店，想看有没有还没解锁的图", "c")], "UK HACHI"),
    ]),
    ("哈奇商店怎么选", "金币奖励、地图名单与收藏。", [
        ("地图或插画", "哈奇有一张还没玩的地图，也有张中意的画。只选一个，你拿哪样？",
         [("地图，想有个新地方可以玩", "w"), ("插画，想留一张我真喜欢看的", "a")], "HACHI"),
        ("音乐或可选角色", "哈奇那里只够解锁一项。你先换一首音乐，还是把中意的人加入可选名单？",
         [("换音乐，准备去画廊安静听一遍", "h"), ("解锁人物，想用熟悉的新面孔打旧图", "i")], "HACHI GALLERY"),
        ("等地图或先解锁人物", "进哈奇店看见一个想试的人，也想攒够金币换地图。你怎么选？",
         [("先解锁人物，想让他参加下一场", "r"), ("先留金币，想等一张完全没碰过的图", "w")], "HACHI UK"),
    ]),
    ("设计室先画哪儿", "地图编辑仅问美术、虚构地形和创作。", [
        ("空白地图的水与山", "设计室开了一张空白图。你先画水岸的轮廓，还是先摆一排山的样子？",
         [("画水岸，想看看几条线能不能连成海湾", "a"), ("摆山，想先试出这张小地图的骨架", "b")], "UK MODES"),
        ("做一片岛还是加方格岸边", "水面的图已经有了大轮廓。你先试加一个小岛，还是继续把岸边的格子修顺？",
         [("加小岛，没准摆进去会比我想的更好看", "creative_edit_trial"), ("修岸边，希望从小地图上一眼认出这一圈", "a")], "UK LOOK"),
        ("改旧图还是空白开一张", "想玩一会儿设计室。你接着改上次那个多山的图，还是从空白处开始画另一张？",
         [("改旧图，还有一处形状没摆成想要的样子", "b"), ("开新图，想试一张平一点的地图", "i")], "UK MODES"),
    ]),
    ("遇到一个自己还没试的入口", "独立和本地选择、挑战和画廊。", [
        ("看图库还是做地图", "标题页几个入口都能开了。你先去画廊看已解锁的图，还是去设计室做一块自己的？",
         [("进画廊，想把之前一路解锁的东西翻一遍", "c"), ("去设计室，很想亲手试试小格拼起来是什么样", "b")], "GALLERY HACHI UK"),
        ("任天堂同一台主机的聚会", "朋友就在旁边。你们是选一张本地对战内置图，还是先看看你在设计室画出来的图？",
         [("先开内置图，想快点和朋友玩一场", "o"), ("先看我的图，想听听他最先注意到哪里", "b")], "VERSUS UK MODES"),
        ("解锁的一首歌或下一场", "前一轮打完后已经在哈奇那儿解锁了歌。你先去画廊听完，还是回挑战室继续打？",
         [("先听完，想知道少了棋盘声音以后这首什么样", "h"), ("回挑战室，刚拿到的评级我还想改一改", "k")], "HACHI GALLERY UK"),
    ]),
    ("怎么收今天这一场", "进度、游戏内收藏和榜单反馈。", [
        ("挑战室看到新等级", "挑战室刚出一个比以前好的评级。你先留张图，还是直接换一张图试试？",
         [("留图，想把第一次进步的画面记下来", "game_recording"), ("换图，今天还有一张没开过", "w")], "UK"),
        ("剧情已经打过一段", "地图上已经看过橙星一段。你再进同一章重看人物，还是开第二套故事看看风格？",
         [("重看那一章，想注意上次没听到的几句", "s"), ("开第二篇，想知道黑洞出场时换没换画面", "w")], "STORY ANIM LOOK"),
        ("棋盘与道具画", "画廊已经有几张图。你找刚解锁的插画看完整构图，还是回故事去对照这些形象在棋盘里长什么样？",
         [("看画廊，解锁时只看见了一眼", "c"), ("去看棋盘，想认一下人物画和小模型差在哪", "a")], "GALLERY LOOK"),
    ]),
    ("重新画过的东西", "卡通人物、重制动画和棋盘。", [
        ("头像和模型", "这次重制让你记得更久的是角色对话头像，还是画成小模型的棋盘？",
         [("头像，安迪开口之前我就知道是他", "r"), ("棋盘，小模型在格子上排开一眼能认出来", "a")], "ANIM LOOK"),
        ("橙星标识或蓝月标识", "关掉游戏后，先想起橙星的暖色标识，还是蓝月那套冷色标识？",
         [("橙星，开场对话的几个人和那个颜色都熟", "r"), ("蓝月，黑白底上那片蓝很容易认出来", "a")], "STORY ANIM"),
        ("加速前听到谁", "回想两篇故事，先记得角色开口说话的声音，还是动画里突然换成的近景？",
         [("角色声音，光读台词时想不到他会这么说", "s"), ("动画近景，棋盘玩久了看到这个很新鲜", "a")], "ANIM LOOK"),
    ]),
    ("什么时候觉得这局有变化", "独立评级、设定和地图变化。", [
        ("第一枚挑战 S", "第一次 War Room 给到 S，最深的是那个字母亮出来，还是得到的金币刚好能解锁内容？",
         [("S 亮出来，之前打过好几回了", "f"), ("换到新东西，想把金币留给我选中的图", "c")], "UK HACHI"),
        ("设计室做出第一张图", "第一张自制地图更记得山和水终于摆到心里想的位置，还是打开它时发现真的能玩？",
         [("摆完的样子，想保留自己改了好久的轮廓", "a"), ("能玩的时候，格子有反应才真像我的一局", "i")], "UK MODES"),
        ("是否重置回合", "重玩旧故事印象更深的是第一次使用重置，还是后来加速走完一段熟悉的画面？",
         [("重置，发现同一回合还能重新试一遍", "t"), ("加速，熟悉的一段不用再花那么久", "pace_flexible")], "UK"),
    ]),
    ("两篇故事留下谁", "两篇已发作品的情节、配音和角色。", [
        ("最初上阵和黑洞出场", "只留一段剧情回忆，你留橙星和蓝月初次见面那段，还是《黑洞崛起》里斯特姆露脸？",
         [("橙星和蓝月，想记住整个故事最早怎么开始", "s"), ("斯特姆，第一次觉得第二篇和前面气氛不一样", "a")], "STORY ANIM"),
        ("安迪或萨米", "橙星三人里，你回想更有印象的是爱研究机器的安迪，还是自信出场的萨米？",
         [("安迪，喜欢他和朋友相处时的反应", "r"), ("萨米，喜欢台词和表情特别一致", "s")], "STORY ANIM"),
        ("哈奇画廊里的东西", "玩久后更记得首次买下插画时，还是在画廊慢慢听到一首旧关的音乐时？",
         [("插画，图在哈奇那儿一出现就想留下", "c"), ("音乐，没在格子上忙时就更听得清", "h")], "HACHI GALLERY"),
    ]),
    ("会拿什么给人演示", "本体的两套故事、界面与创作。", [
        ("给同好看一段", "别人只看两分钟。你先放一段重做的角色动画，还是打开设计室给他看自己的水面地图？",
         [("放动画，想让人先认一认这次的新画风", "a"), ("打开我的图，想看他注意到哪里", "b")], "ANIM UK"),
        ("挑战页或哈奇解锁", "再打开游戏，你会先翻哪段旧记录？一张 War Room 的 S 评价，还是哈奇那里我选中的新图？",
         [("S 评价，想看看当时在什么图拿下的", "game_recording"), ("哈奇新图，下次也许开一局自己没看透的地图", "w")], "UK HACHI"),
        ("两盒看似一盒", "为什么会记得这个合集？一打开就是两套故事，还是同一套角色还可以在独立挑战里再玩？",
         [("两套故事，喜欢一篇走完还有另一篇能接", "s"), ("独立挑战，喜欢原角色还能放进新的图里", "i")], "ID STORY UK"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'AWRCS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'AWRC_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="回想任天堂 Switch 原生重制版，按自己玩过的故事和解锁内容回答。没玩过本地对战可换一道单人题。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="advancewarsrebootswitch", title="高级战争1+2 重制营地", game_ids=["advance-wars-1-2-re-boot-camp"],
    scope="WayForward 和 Nintendo 在 Switch 正式发行的同一盒重制合集，两套故事、设计室、挑战室、哈奇商店、画廊、本地对战。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "官方英文 Advance Wars 1+2: Re-Boot Camp，2023-04-21 发行。中文用库内通称《高级战争1+2 重制营地》；官方语言列表不包括中文，题中用中文释义并保留必要菜单名。",
        "两套单人故事属于这个 Switch 游戏；主问题均可单人完成。所有地图、设置、画廊和本地多人事项按重制版公开说明。",
        "游戏币仅指内置奖励。无在线依赖，不使用 GBA 原版、DS 续作或现实军事用法。",
    ],
    modes=[dict(id='default', label="高级战争1+2 重制营地 · Nintendo Switch", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
