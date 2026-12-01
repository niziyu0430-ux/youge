"""占山为王2 Steam Windows 本体专属答卷。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("KOH_store", "BananaDogGames 占山为王2 Windows 商店",
           "https://store.steampowered.com/app/3946630/?l=schinese",
           "official_store", "卡通色块地图、80 多关、资源解锁、20 多种可强化角色、15 多种符文组合。"),
    source("KOH_patch", "首期官方修复及功能更新",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3946630&count=40&maxlength=3000",
           "official_update", "公告 1811772772633491 的符文自动按等级排序、教程提示修复、中文成就与升级信息。"),
    source("KOH_green", "绿色半岛关卡的官方截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3946630/edce43cd1bb324a60095304586e3acbfbfbd6a5e/ss_edce43cd1bb324a60095304586e3acbfbfbd6a5e.1920x1080.jpg?t=1759453122",
           "official_store", "浅绿色地盘、林地、右侧蓝水、三色地块、屏角数字和暂停。"),
    source("KOH_sand", "浅黄荒地关卡的官方截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3946630/eee7be25a9fd75844c48b35f5cfc672cbdd74388/ss_eee7be25a9fd75844c48b35f5cfc672cbdd74388.1920x1080.jpg?t=1759453122",
           "official_store", "浅黄地形、多个小图标与 5/10/15/20 的点位数字。"),
    source("KOH_night", "深灰色地图关卡的官方截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3946630/57030f6e84ca593ef52df7224a32dec491dedcc4/ss_57030f6e84ca593ef52df7224a32dec491dedcc4.1920x1080.jpg?t=1759453122",
           "official_store", "灰面道路、三色区域、地块数值和右上角暂停。"),
    source("KOH_frost", "霜色地图官方截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3946630/a26a7cb43cc6b2de050dc91d830137620c5f6464/ss_a26a7cb43cc6b2de050dc91d830137620c5f6464.1920x1080.jpg?t=1759453122",
           "official_store", "浅灰背景、中央蓝水、紫橘青红的地块和数字。"),
    source("KOH_purple", "紫林岛屿关卡官方截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3946630/fa961d8a519e617709e422b704fe6afb7133f071/ss_fa961d8a519e617709e422b704fe6afb7133f071.1920x1080.jpg?t=1759453122",
           "official_store", "紫色森林、少数彩图、带小锁的点位和数字。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("rune", "符文选择", (
        ("符文清单按等级排好了，你这次会先从哪儿挑？",
         "从等级高的里挑一个熟组合|往下找没搭过的符文", "g i", "KOH_store KOH_patch"),
        ("想给这轮换一套符文，你会先试几处变化？",
         "先只换掉其中一枚|换成一套以前没用过的搭配", "f i", "KOH_store KOH_patch"),
        ("比过自动排好的两组符文，你留哪种搭配？",
         "效果熟、用起来顺手的|还有一个没看过效果的", "h w", "KOH_store KOH_patch"),
    )),
    ("mapread", "有数字的色块地图", (
        ("绿色半岛刚打开，你先读哪块画面？",
         "先扫地块上的小数字|顺着水岸认清有几块颜色", "p w", "KOH_green"),
        ("浅黄地图上摆满 5、10、15、20，你怎么认图？",
         "先按数字把点位看一遍|先跟着地块形状把图分开", "p w", "KOH_sand"),
        ("霜地中央有片浅蓝水面，看新图你会先认什么？",
         "拿水面当方位参照|先找我方地块的颜色", "w p", "KOH_frost"),
    )),
    ("pausing", "关卡暂停", (
        ("第一次看到深灰地图，你会什么时候按暂停？",
         "开场先停下把图看清|先看动态，哪里没懂再停", "p f", "KOH_night"),
        ("绿地关进到一半，左上角数值变了，你怎么办？",
         "暂停确认改的是哪一项|不暂停，接着观察变化", "p t", "KOH_green"),
        ("雪白地图切进去就有好几种旗色，怎么把画面看清？",
         "用右上暂停扫一遍|先记自己那块颜色再继续", "p q", "KOH_frost"),
    )),
    ("levels", "八十多关的进度", (
        ("下班只够试一关，你会进新地形还是回熟关？",
         "开下一关看看地图换成了什么|回熟关把操作练顺", "w t", "KOH_store"),
        ("新关打开是没见过的紫林，你想接着玩还是回去养成？",
         "先记住新图再走一轮|回成长页把该升的升完", "w g", "KOH_store KOH_purple"),
        ("过了一个地图配色熟悉的关卡，你下一步想看什么？",
         "看这关还有没做的成就|开后面的新关卡", "c q", "KOH_store KOH_patch"),
    )),
    ("growth", "解锁和强化", (
        ("攒到资源后，你优先解锁新的还是提升熟悉的？",
         "开一个没用过的角色|把常用的角色再升一次", "c g", "KOH_store"),
        ("升完一次数值后，你还打算把资源怎么花？",
         "留一些等新解锁|继续把同一项升级做完", "y g", "KOH_store"),
        ("成长页有好几块可选，你今天只做一件。",
         "核对某个升级的变化|回去配一套符文", "f b", "KOH_store KOH_patch"),
    )),
    ("tint", "地图风格选择", (
        ("绿地和沙黄两种图都见过，这次想重玩哪种？",
         "树和水边一眼认出来的绿地|空旷一点、数字好读的沙地图", "a p", "KOH_green KOH_sand"),
        ("深灰图里的青色地块很亮，你下一眼会看哪里？",
         "扫周边灰地的小数字|看路怎么连到别处", "p w", "KOH_night"),
        ("紫色森林图有些小锁，你会怎么处理没认清的标记？",
         "停一下先看哪些点有锁|先认清没锁区域的颜色和位置", "p w", "KOH_purple"),
    )),
    ("achievements", "中文版成就", (
        ("成就有中文了，你过完一关会先做什么？",
         "读新亮的成就名|继续下一关，晚点再回来看", "c q", "KOH_patch KOH_store"),
        ("新关卡进度和成就列表都能接着补，你优先哪边？",
         "回列表挑一项还没拿的成就|沿关卡继续开新地图", "c w", "KOH_patch KOH_store"),
        ("之前没看过成就条目，你打算怎么逛中文版？",
         "先补读已经解锁好几项的条件|从没亮的条目挑一个试", "s q", "KOH_patch"),
    )),
    ("familiar", "短关练习安排", (
        ("只剩几分钟，你用熟图练操作还是开一个没见过的关？",
         "进熟图看自己能否操作更顺|点开下一张地图认颜色", "t w", "KOH_store"),
        ("符文搭完以后，你会用哪种图试？",
         "用玩熟的浅绿地图做对照|换到色块布局不同的灰地图", "f i", "KOH_store KOH_green KOH_night"),
        ("刚过紫林关没记清数字，你更愿意做什么？",
         "回去核对自己记错的位置|按进度继续开下一张图", "p q", "KOH_purple KOH_store"),
    )),
    ("art", "小地图回顾", (
        ("如果留一张占山为王2地图截图，你会选哪张？",
         "有蓝水和树丛的半岛|有一整片深紫树林的图", "a w", "KOH_green KOH_purple"),
        ("霜色那关有哪个小细节你最容易认出来？",
         "地面中间的蓝水|几块颜色很深的地盘", "w a", "KOH_frost"),
        ("浅黄地图让你记得更久的是哪样？",
         "很多数字贴着小图标|画面两侧的沙地和枯树", "p a", "KOH_sand"),
    )),
    ("rune_memory", "符文习惯回顾", (
        ("平时打开符文清单，你实际最常做什么？",
         "看刚升过的符文排到哪|翻以前漏掉的小组合", "g i", "KOH_store KOH_patch"),
        ("觉得符文搭配顺手，通常因为什么？",
         "背得出几枚熟悉的效果|能用不常用的符文配出一套", "h i", "KOH_store KOH_patch"),
        ("成长和换搭配这两块，你更愿意把时间留给哪边？",
         "把常用角色的升级连起来|整理能搭成套的几枚符文", "g b", "KOH_store KOH_patch"),
    )),
    ("reading", "游戏界面习惯", (
        ("几盘下来，你觉得左上数字和地块数字哪个更有用？",
         "左上角那几项变化|地块旁边每个小数字", "f p", "KOH_green KOH_night"),
        ("地图越复杂，你回想起来越清楚的是哪个部分？",
         "自己先认准的那一块颜色|整张图是树林还是雪地", "p a", "KOH_green KOH_frost"),
        ("你最喜欢暂停之后怎么用那点时间？",
         "把没看清的图标扫一遍|回想刚看到的数字变化", "p f", "KOH_green KOH_night"),
    )),
    ("longrun", "成长与地图回顾", (
        ("连续开了好几关，最想留住哪种进度？",
         "解锁出一项以前没有的内容|图鉴式回想见过哪些地形", "c w", "KOH_store"),
        ("从绿地、黄地到紫林，你最想复习什么？",
         "对照三张图上各处颜色|回到其中一张练熟操作", "a t", "KOH_green KOH_sand KOH_purple"),
        ("提到那次玩得久的晚上，你先记住了什么？",
         "升级时终于走完一档的感觉|过完关看到下一张图的样子", "g w", "KOH_store"),
    )),
]


PACKS = [pack(
    "kinghill2", "占山为王2", ["steam-3946630"],
    "Steam Windows 《占山为王2》3946630（2025），BananaDogGames",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("只采用本体官方截图、符文与成长说明、十月正式版补丁；关卡以虚构数字地图和界面辨识作为行动背景。",),
)]
PACKS[0]['sources'] = SOURCES
