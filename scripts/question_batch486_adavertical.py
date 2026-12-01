"""阿达三国志2019竖版 Windows 题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("ADAV_store", "阿达游戏竖版商店页",
           "https://store.steampowered.com/app/952120/?l=schinese",
           "official_store", "单人及 PvP 域外门槛、人物对白和水月洛神。"),
    source("ADAV_hero", "阿达游戏竖版图 1",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/952120/ss_0272f3313b8791933ea6ed126ee7310befa0df72.1920x1080.jpg?t=1667182827",
           "official_store", "马超详情、四个页签、可装备用途、左右人物箭头。"),
    source("ADAV_map", "阿达游戏竖版图 2",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/952120/ss_232bf23cbca477c62fb526417d2ed27cb9190b9a.1920x1080.jpg?t=1667182827",
           "official_store", "南北走向的窄版地图、河流与雪地。"),
    source("ADAV_list", "阿达游戏竖版图 3",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/952120/ss_b3f06b362cbb0015a1d0de492a03df1203416b86.1920x1080.jpg?t=1667182827",
           "official_store", "全屏点将、常用全部红金、童渊与曹冲等卡面。"),
    source("ADAV_border", "阿达游戏竖版图 4",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/952120/ss_6ab972ec61f41651109e9ff666b080415bd13572.1920x1080.jpg?t=1667182827",
           "official_store", "竖向域外地图、洛阳虎牢关、12 天阶段、大事记结算。"),
    source("ADAV_home", "阿达游戏竖版图 5",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/952120/ss_ebd0b0b24e2ecd1604da37a62578e8668ffb7944.1920x1080.jpg?t=1667182827",
           "official_store", "偏安一隅首页、任务邮件帮助、得天下和水月洛神入口。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("start", "偏安一隅首页", (
        ("竖屏首页还写着偏安一隅，你先点任务还是从地图认城？",
         "打开任务提示|先认屏幕里的城", "q w", "ADAV_home ADAV_map"),
        ("邮件和任务都在首页右边，你刚回来，先点哪个？",
         "读有提醒的任务|先翻邮件", "q y", "ADAV_home"),
        ("首页上边摆着福利和水月洛神，你先打开哪边？",
         "先看水月洛神的文字|开福利页看完再说", "s g", "ADAV_home ADAV_store"),
    )),
    ("portrait", "竖屏主地图", (
        ("在竖屏得天下里划到雪山，你还要继续往下看吗？",
         "顺着河道继续往下滑|先回上段把几个地名看完", "w q", "ADAV_map"),
        ("要从一段河弯找回上一屏的位置，你先认什么？",
         "城旁旗子的颜色|河流怎么拐弯", "p w", "ADAV_map ADAV_border"),
        ("竖屏地图只能看到眼前这一段，你打算怎么逛？",
         "把当前区域一座座点完|先拖到没见过的地方认地形", "q w", "ADAV_map"),
    )),
    ("list", "满屏点将", (
        ("满屏卡片里要找曹冲，你从哪一栏动手？",
         "点搜索直接定位|留在全部页往下刷|切红栏缩小范围", "p w y", "ADAV_list"),
        ("翻到满屏的武将，只有时间细看一张。你会挑谁？",
         "翻以前很少留意的曹冲|看看已经熟悉的诸葛亮", "w r", "ADAV_list"),
        ("常用栏开着，你想看人物外形怎么办？",
         "留在常用挨个翻|切全部看看陌生卡面", "h a", "ADAV_list"),
    )),
    ("machao", "马超人物页", (
        ("竖屏打开马超详细页，最先翻哪一块？",
         "装备页看看有哪些格|酒丹页看看进度|属下页看看组成", "b g y", "ADAV_hero"),
        ("马超详细页两边有换人箭头，你会怎么翻？",
         "直接顺着箭头看下一位|关掉详情从名册挑一个", "w p", "ADAV_hero ADAV_list"),
        ("马超页里放着六个装备格，你先看手边的哪块？",
         "看白马那格|留在属性表对比数字|回名册看同排的人", "a p c", "ADAV_hero ADAV_list"),
    )),
    ("calendar", "域外阶段时间", (
        ("域外页写着第十二天结算，你刚进来先点什么？",
         "翻大事记|点结算看奖励说明|先看地图上几片旗子", "s q w", "ADAV_border"),
        ("这阶段快结束了，你只有一会儿时间，先查哪？",
         "点战局看阶段变化|进结算核对准备领什么", "p g", "ADAV_border"),
        ("域外结算前最后一次打开竖屏，你更想看哪里？",
         "翻大事记找这期的变化|回主城看地图上的标记", "s w", "ADAV_border"),
    )),
    ("place", "域外洛阳页面", (
        ("一屏里刚看到洛阳和虎牢关，你想先认哪个地名？",
         "先找洛阳旁边还有哪些城|看虎牢关在河湾哪一边", "w p", "ADAV_border"),
        ("域外主城按钮在右侧，你是回主城还是继续认地图？",
         "点主城把视图拉回熟处|先看看紫旗附近的地名", "h w", "ADAV_border"),
        ("从得天下进入域外，画面上多了结算和大事记。先去哪？",
         "打开结算弄清阶段节奏|翻大事记看这一轮发生了什么", "p s", "ADAV_border ADAV_home"),
    )),
    ("progress", "首页与域外模式转换", (
        ("城数到了域外门槛，你想从首页先去哪？",
         "开左下角的域外入口|照常进得天下续玩", "o q", "ADAV_store ADAV_home"),
        ("域外翻了半天回到偏安一隅的首页，你会再点哪？",
         "回点将看看人物|回单人地图找下一个地方", "c w", "ADAV_home"),
        ("域外逛了一会儿，临下线你还想去哪？",
         "回首页读邮件|留在域外看完这一页大事记", "y s", "ADAV_border ADAV_home"),
    )),
    ("tabs", "手机样式 PC 操作", (
        ("从点将退回竖屏底栏，你今天想再开哪个图标？",
         "招贤，看有谁没见过|酒丹，核对人物进度|仓库，看看还剩什么", "c g y", "ADAV_list ADAV_home"),
        ("马超和其他卡面都可以满屏细看，你会怎么对照？",
         "在详情用左右箭头翻|回点将页并排看几张卡", "w p", "ADAV_hero ADAV_list"),
        ("马超页切进装备后，你打算怎么接着逛？",
         "留在这一页挨格检查|去看其他人的资料", "b w", "ADAV_hero ADAV_list"),
    )),
    ("nostalgia", "竖版首页回顾", (
        ("哪处让你最容易想起刚打开竖版的那会儿？",
         "首页上方的水月洛神|刚开局「偏安一隅」下的城影", "s a", "ADAV_home"),
        ("说到竖版底栏，你最熟的是哪片画面？",
         "满屏铺开的点将卡|点完得天下出现的窄地图", "c w", "ADAV_list ADAV_map ADAV_home"),
        ("竖屏帮助、任务、邮件都挤在一个角上，你用得最多的是哪个？",
         "任务|邮件|帮助", "q o p", "ADAV_home"),
    )),
    ("records", "阶段回忆", (
        ("哪样最像你每次打开域外的固定动作？",
         "先瞄阶段结算日|先翻大事记|先沿河找熟城", "y s w", "ADAV_border"),
        ("洛阳那屏上还留着哪些印象？",
         "河湾旁几面颜色不同的旗|页面最上面的十二天提醒", "a y", "ADAV_border"),
        ("竖版单人和域外你都开过后，先记得哪种体验？",
         "看几个人的点将卡和个人养成|追着域外阶段翻记录", "g k", "ADAV_list ADAV_border"),
    )),
    ("faces", "名册记忆", (
        ("童渊和周瑜都排在前几格，你更常回头看谁？",
         "童渊，想看少见的人物|周瑜，想看熟人的画法", "c a", "ADAV_list"),
        ("翻过竖版人物页后，马超给你最深的印象是什么？",
         "全身立绘里那套配色|右侧一整块星级和属性", "a g", "ADAV_hero"),
        ("看见曹冲和庞统相邻的卡面，你更在意什么？",
         "角色画得好不好认|点进去能看到多少成长细节", "a g", "ADAV_list ADAV_hero"),
    )),
    ("writing", "角色与水月洛神", (
        ("提起水月洛神，最吸引你回去看的是什么？",
         "甄宓和《洛神赋》的文字|这个入口就摆在常去的首页", "s h", "ADAV_store ADAV_home"),
        ("如果只留一张竖版界面的印象，你会留哪张？",
         "首页黄昏时的城楼背影|得天下的雪地和水道", "a w", "ADAV_home ADAV_map"),
        ("记起这款的三国人物，你更喜欢看哪种细节？",
         "曹冲这样的熟名字做成了哪张卡|老角色换了情绪以后怎么说话", "c s", "ADAV_list ADAV_store"),
    )),
]


PACKS = [pack(
    "adavertical", "阿达三国志2019 竖版", ["steam-952120"],
    "Steam Windows 竖版 952120，阿达游戏独立发行版",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("按竖版独立应用的满屏点将、初始都城、水月洛神和域外十二天结算页面出题；与横版标注版本关系，保留独立题库。",),
)]
PACKS[0]['sources'] = SOURCES
