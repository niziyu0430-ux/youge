"""三国.群英录 Windows 和 macOS 游戏专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("GCR_store", "DRAGONJOY Studios 三国.群英录 同 App 商店",
           "https://store.steampowered.com/app/3839930/?l=schinese",
           "official_store", "独立角色、技能与专属剧情、动态羁绊、周瑜小乔及刘关张示例。"),
    source("GCR_w", "该 Steam 本体实机·王异",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3619636482",
           "firsthand_gameplay", "蓝衣王异特殊武将介绍、绿色星栏和单独技能图标。"),
    source("GCR_g", "该 Steam 本体实机·关银屏",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3619636110",
           "firsthand_gameplay", "蜀方关银屏人物背景、属性图、四个技能图标。"),
    source("GCR_z", "该 Steam 本体实机·张春华",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3619635863",
           "firsthand_gameplay", "魏方张春华蓝紫立绘、形象、成长与简介。"),
    source("GCR_m", "该 Steam 本体实机·吴国太",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3619635500",
           "firsthand_gameplay", "大红吴国太人物介绍、培养星和武将技能。"),
    source("GCR_b", "该 Steam 本体实机·步练师",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3619634902",
           "firsthand_gameplay", "吴方步练师紫衣、武将简介、雷达图与技能。"),
    source("GCR_x", "该 Steam 本体实机·小乔",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3612948663",
           "firsthand_gameplay", "粉衣伞面、右侧六维雷达图、技能与武将缘分。"),
    source("GCR_h", "该 Steam 本体实机·黄月英",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3608635963",
           "firsthand_gameplay", "黄色立绘、治疗等武将特性、技能图标和缘分头像。"),
    source("GCR_art", "官方赵云卡牌页面展示",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3839930/ba93c20f0081dab89c00271554894c8fce0a06de/ss_ba93c20f0081dab89c00271554894c8fce0a06de.1920x1080.jpg?t=1752810301",
           "official_store", "赵云形象与同列武将选择缩略卡；仅用于人物外形及选卡。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("wang", "王异特殊武将", (
        ("在特殊武将页翻到王异，你先读简介还是看技能？",
         "把右侧简介读完|先看看下方单独的技能格", "s p", "GCR_w"),
        ("王异的蓝衣立绘和绿色星栏同时显示，你先看哪块？",
         "先看立绘配色|先核对星栏的位置", "a g", "GCR_w"),
        ("普通详情页看多了，换到王异的特殊页怎么读？",
         "先比比同一个位置少了什么|先把这个人的故事读完", "p s", "GCR_w GCR_z"),
    )),
    ("guan", "关银屏人物详情", (
        ("打开关银屏后，你会先看武将简介还是属性图？",
         "先读她跟关家的关系|先看属性的形状和分布", "s p", "GCR_g"),
        ("关银屏四个技能标出来，你接下来想怎么查？",
         "挨个辨认技能图标|先回去读她的武将故事", "t s", "GCR_g"),
        ("关银屏那页要翻到下个人，你愿意多停在哪？",
         "右侧那张属性图|左侧的绿色立绘", "p a", "GCR_g"),
    )),
    ("zhang", "张春华的养成偏好", (
        ("刚看完王异，又翻到张春华，你先核对两人哪一项？",
         "上排的魏方标记和简介|下方技能有几个图标", "c p", "GCR_w GCR_z"),
        ("在张春华页，你有几分钟准备培养人物，会先查什么？",
         "看星栏还差哪一档|查已显示的技能图标", "g b", "GCR_z"),
        ("有个第一次来玩的朋友问张春华是谁，你会给他看什么？",
         "先把她的简介打开|从人物大图先认脸", "s o", "GCR_z"),
    )),
    ("wu", "吴国太和步练师", (
        ("吴国太和步练师都在吴方名册，今天想先认真看谁？",
         "看吴国太的人物简介|先对照步练师的属性图", "s p", "GCR_m GCR_b"),
        ("把两个吴方武将同时记下来，你更习惯记哪处？",
         "各自的星和技能图标|红衣吴国太和紫衣步练师", "p a", "GCR_m GCR_b"),
        ("吴国太的页签开着，下一步只看一处。",
         "读下方技能的说明|接着翻步练师的人物背景", "b s", "GCR_m GCR_b"),
    )),
    ("xiaoqiao", "小乔缘分页", (
        ("小乔的持伞立绘旁边有缘分头像，你先看哪边？",
         "先认缘分头像里的人|先看看伞和衣服的画法", "c a", "GCR_x"),
        ("在小乔页只剩几分钟，你会留在技能栏还是缘分栏？",
         "对照下方技能图标|翻缘分看看和谁同栏", "p b", "GCR_x"),
        ("看到小乔和周瑜有动态羁绊，你先想弄清哪一件？",
         "先在人物资料里看这两位|去查搭配条件", "s b", "GCR_x GCR_store"),
    )),
    ("huang", "黄月英特性页面", (
        ("黄月英介绍有治疗字样，你准备先看哪里？",
         "先读特性文字|对照六维图找对应的一角", "s p", "GCR_h"),
        ("黄月英的缘分栏有几张灰头像，你会怎么逛？",
         "逐个认这些头像是谁|先看当前亮出的技能位", "c p", "GCR_h"),
        ("想找能给同伴帮忙的角色时，你打开黄月英先看啥？",
         "人物特性列上写的能力|旁边的武将技能符号", "b p", "GCR_h"),
    )),
    ("figures", "卡面筛选", (
        ("打开带赵云大头像的一列名册，你下一位会选谁？",
         "挑同列里认识的人|从没认出来的缩略图选一张", "r w", "GCR_art"),
        ("只来得及翻一位三国人物，你想从哪种开始？",
         "先找刘关张的三人缘分|翻一位刚见面的角色资料", "b w", "GCR_store"),
        ("从名册切到一位武将详情，你要做的第一件事是什么？",
         "把介绍读完再判断|先看显示的星和技能", "s p", "GCR_g GCR_z"),
    )),
    ("rings", "觉醒与玩家选择", (
        ("你想研究一位已有武将，会从哪条路着手？",
         "顺他的独立技能配置看|先看他自己的剧情", "b s", "GCR_store"),
        ("小乔和黄月英的技能栏都读完了，你还准备先花时间在哪？",
         "查人物之间的缘分和组合|继续把两个人物各自练熟", "b t", "GCR_x GCR_h GCR_store"),
        ("章末有空再看一位角色，你会怎么挑？",
         "按已经看过的故事选熟面孔|找技能配置完全不同的试试", "r i", "GCR_store"),
    )),
    ("intro", "武将简介回顾", (
        ("回想名册里你第一次认真读完的故事，更像哪一种？",
         "王异这样的特殊人物|关银屏这样的将门后辈", "c s", "GCR_w GCR_g"),
        ("切到魏方武将后，张春华给你留下什么印象？",
         "蓝紫衣服和完整立绘|简介里写她跟西晋人物的关系", "a s", "GCR_z"),
        ("吴国太和步练师哪个页面更会让你停下来？",
         "吴国太，看看简介里出现的几代人|步练师，看看人物和配色", "s a", "GCR_m GCR_b"),
    )),
    ("cardfeel", "卡面视觉偏好", (
        ("想起本作的人物页，哪张图你一眼能认出？",
         "打伞的小乔|黄色衣服的黄月英", "a c", "GCR_x GCR_h"),
        ("关银屏和张春华都是左右分栏，你最习惯先看哪侧？",
         "左边整个人物图|右边详细简介和技能", "a p", "GCR_g GCR_z"),
        ("看了几个吴方人物之后，你会记住哪些差别？",
         "相同阵营各不相同的造型|技能图标和雷达图的差别", "a b", "GCR_m GCR_b"),
    )),
    ("data", "技能和缘分回顾", (
        ("小乔和黄月英都能翻缘分，你更爱在那一栏找什么？",
         "以前没认出的名字|熟人物之间为什么会连上", "c s", "GCR_x GCR_h"),
        ("玩过一个阶段，人物页最常回看什么？",
         "星和属性变了没有|有没有新的缘分人物能对上", "g b", "GCR_g GCR_x"),
        ("从王异的特殊页回到普通武将，你最容易注意到什么？",
         "图标栏里摆了几枚技能|两种界面的立绘排法", "p a", "GCR_w GCR_z"),
    )),
    ("names", "人物偏好回顾", (
        ("如果只留一张小图做记号，你会截哪一块？",
         "小乔那行缘分头像|步练师下方的技能图标", "c b", "GCR_x GCR_b"),
        ("提到群英录里的魏方武将，你先记起谁的详情？",
         "蓝衣的王异|紫蓝衣配羽饰的张春华", "c a", "GCR_w GCR_z"),
        ("再开群英录的时候，你想继续哪类玩法？",
         "多翻一位还没读过的简介|把常用的角色技能整理一遍", "s b", "GCR_store GCR_g GCR_z"),
    )),
]


PACKS = [pack(
    "generalsrecord", "三国.群英录", ["steam-3839930"],
    "Steam Windows、macOS 正式版 3839930，DRAGONJOY Studios",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("场景以该 App 真实的王异、关银屏、张春华、吴国太、步练师、小乔、黄月英武将页面为主，对照官方卡牌介绍；不考活动、消费或现实战术。",),
)]
PACKS[0]['sources'] = SOURCES
