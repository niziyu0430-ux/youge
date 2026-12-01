"""Uncle GoodBen History of Kingdoms 三国志 Windows 题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("HOK_official", "Uncle GoodBen PC 商店",
           "https://store.steampowered.com/app/4553610/?l=schinese",
           "official_store", "中文副名天下归一、半即时、人才卡、城市管理、近八百头像与能力可编辑。"),
    source("HOK_news", "Uncle GoodBen 官方补丁",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=4553610&count=40&maxlength=3000",
           "official_update", "1.2.1 半速与人物头像；1.2.0 自定义剧本；1.1.9 资源城市、剧本说明短片；1.1.8 人才卡头像。"),
    source("HOK_report", "官方月度首次报告截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4553610/18b0b2cfcb9cd20a2244ec60ec50b46ca6fd0776/ss_18b0b2cfcb9cd20a2244ec60ec50b46ca6fd0776.1920x1080.jpg?t=1781795322",
           "official_store", "月度税率、政治稳定、人口增长、金钱等收入、铁矿木材石材；程普和黄盖人才卡。"),
    source("HOK_scenario", "官方剧本选择截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4553610/d940531934e04a6ca1083d8b239554ce4bd34b79/ss_d940531934e04a6ca1083d8b239554ce4bd34b79.1920x1080.jpg?t=1781795322",
           "official_store", "191、196、200、208、211、219、222、227 八个原始剧本和势力图、党派图例。"),
    source("HOK_map", "官方着色势力图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4553610/b0a8301a519a8ed004390922961ee899590382a5/ss_b0a8301a519a8ed004390922961ee899590382a5.1920x1080.jpg?t=1781795322",
           "official_store", "各势力用色块及城市名区别，上方势力旗帜。"),
    source("HOK_talent", "官方人才卡近景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4553610/7fd4e418adb278a92e8cce7be3628f9672d6636d/ss_7fd4e418adb278a92e8cce7be3628f9672d6636d.1920x1080.jpg?t=1781795322",
           "official_store", "年代、人物立绘、红格能力与特长的卡片顺序。"),
    source("HOK_rules", "官方规则面板",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4553610/1a71d1d9abadede280da39fc474ff40c462af1c9/ss_1a71d1d9abadede280da39fc474ff40c462af1c9.1920x1080.jpg?t=1781795322",
           "official_store", "核心人才发放、卡片次数、生卒年、随机能力技能、初始发牌数量、保存与复原。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("report", "每月结算处理", (
        ("月度首次报告弹出，你先看左边结算还是右边发的卡？",
         "先对照左边这月收入|翻现领到的人才卡", "y c", "HOK_report"),
        ("人口涨了，金钱收入没到预期，你先查哪项？",
         "回头看上方税率与稳定度|先对照资源栏里还剩什么", "p y", "HOK_report"),
        ("这月时间不多，收起报告前你还想核对哪边？",
         "记下铁矿木材石材|看看新发人才是哪两位", "y c", "HOK_report"),
    )),
    ("cards", "程普与黄盖", (
        ("同一份报告发了程普和黄盖，你先对照什么？",
         "对比两张卡片的红格|先看人物年代和立绘", "p a", "HOK_report HOK_talent"),
        ("新发人才里有两张熟面孔，你想先读哪一项？",
         "翻红格下方的特长|记一下两个人各自的生卒年", "b s", "HOK_report HOK_talent"),
        ("在人才卡页还要看一会儿，你更想找什么？",
         "看看当前缺哪类能力|找以前没遇过的武将", "y c", "HOK_talent HOK_official"),
    )),
    ("scenarios", "年份和势力选择", (
        ("剧本可选 196 拥立献帝和 219 三足鼎立，你开哪个？",
         "开 196 年，看群雄还在时的局面|开 219 年，从熟悉的三足格局起步", "w s", "HOK_scenario"),
        ("翻到 227 年出师表剧本，你想先读说明还是看势力图？",
         "读完这段背景|先用地图认各家地盘", "s w", "HOK_scenario HOK_news"),
        ("191 年和 200 年的开局都想试，你这次选哪年？",
         "先开 191 年，从群雄割据开始|直接开 200 年，试另一种初始局面", "s i", "HOK_scenario"),
    )),
    ("random", "人才卡规则", (
        ("重开前看到人才能力可随机，你怎么设？",
         "用原能力，沿熟悉数值玩|打开随机，看看名将能变成什么样", "p i", "HOK_rules"),
        ("人才卡可以按生卒年限制也可以关闭，你更想怎么玩？",
         "按年代出人|暂时关掉，搭不同年代的人", "s i", "HOK_rules"),
        ("初始发牌有几档，你第一次试新剧本选哪类？",
         "少发一点，好把开局几张认透|发更多，留出选人的空间", "t b", "HOK_rules"),
    )),
    ("speed", "半即时游戏速度", (
        ("新剧本刚起步，你打算开半速还是照常？",
         "开半速，把来信和菜单看清|按平常速度，先感受进程", "p f", "HOK_news"),
        ("第一次看着版图自动更新，你会用半速做什么？",
         "对照哪几块颜色变了|等下次报告出来，再慢慢看", "w y", "HOK_news HOK_map HOK_report"),
        ("只想试一下新版本的节奏，你怎么安排？",
         "一开场就用半速适应|平速开局，等要仔细看时再改", "t f", "HOK_news"),
    )),
    ("editor", "新版自定义剧本", (
        ("想改一轮开局，你会先动剧本还是人才？",
         "进自定义剧本调整背景|从人才头像和能力开始改", "i a", "HOK_news HOK_official"),
        ("给旧人物调整时，你先想改哪一项？",
         "动红格的能力，做一种新角色|换头像，做一张顺眼的卡", "b a", "HOK_official HOK_talent"),
        ("自定义剧本还差一点，你临下线先收哪件事？",
         "把这次开局设定整理完整|把两张人物头像先换好", "y a", "HOK_news HOK_official"),
    )),
    ("resources", "资源城市及月报", (
        ("版本里有出铁矿、木材、石材的城市，去哪查看？",
         "先用城市页找新资源来源|先看月报里现有的三种存量", "w y", "HOK_news HOK_report"),
        ("当月领到人才卡也有资源报告，你会先用哪份信息？",
         "看三种资源够不够下月用|看人才缺的那栏有没有补上", "y b", "HOK_report"),
        ("下次进游戏想先确认城市产出，你准备怎么读？",
         "先看月报汇总|进城市列表逐个找产出", "f p", "HOK_news HOK_report"),
    )),
    ("contrast", "势力地图读法", (
        ("刚进剧本选择，你先扫年份列表还是右侧小图？",
         "沿年份选自己熟悉的一段|先看看谁在什么位置", "s w", "HOK_scenario"),
        ("右边有地图，旁边有一大列色点。你怎么用它？",
         "用色点认各家名字|先记大块地图颜色和位置", "p w", "HOK_scenario HOK_map"),
        ("开局换了一个年月，你会先比较什么？",
         "地图城点有没有变|有没有换成别的人才开局", "w c", "HOK_scenario HOK_official"),
    )),
    ("familiar", "初次报告回顾", (
        ("回想你最熟的一次月度报告，哪项先进入视线？",
         "税率和政治稳定度|右边列出的人才卡", "y c", "HOK_report"),
        ("重看过去一局，最想记下哪次增长？",
         "铁矿木材石材的数量涨了|人才逐月加进了名册", "g c", "HOK_report"),
        ("你最能一眼认出哪处原始界面？",
         "有红格的一张张人才卡|多种颜色的小方点地图", "p w", "HOK_talent HOK_scenario"),
    )),
    ("setting_memory", "规则偏好回顾", (
        ("试过游戏规则页后，最想保留哪样？",
         "调整最开始能拿到几张人才卡|规定不同年代的人能不能一起用", "b s", "HOK_rules"),
        ("下次重开还想照什么设置？",
         "保留历史生卒年和原能力|继续试随机能力和技能", "s i", "HOK_rules"),
        ("你通常从改规则里得到什么乐趣？",
         "改一条后看它带来什么变化|把常玩的那套条件固定下来", "f h", "HOK_rules"),
    )),
    ("art", "人物和地图的风格", (
        ("有两张图能留下，你更想截哪个？",
         "程普黄盖并排的卡面|势力图上城市一颗颗排开", "a w", "HOK_report HOK_scenario"),
        ("人才名册很大，你最常回想起的是哪种卡片？",
         "几位熟人的画像和年代|同角色能力红格的分布", "a p", "HOK_talent HOK_official"),
        ("换过自设头像以后，你更在意哪块？",
         "自己配的图放进卡片合不合适|来日再遇到他会不会一眼认出来", "a r", "HOK_official HOK_talent"),
    )),
    ("reopen", "回到三国志天下归一", (
        ("再玩一晚，你想从月报继续还是回年份页？",
         "在旧局接上月报和收入|换一个未试的开场年月", "y w", "HOK_report HOK_scenario"),
        ("新的自定义剧本出来时，你先想做什么？",
         "搭一个不同的历史开场|读一遍现成剧本的说明短片", "i s", "HOK_news"),
        ("同一局开了几晚，你最想保留哪项变化？",
         "越来越熟的城市和颜色分布|人物卡从少到多的过程", "w c", "HOK_map HOK_report"),
    )),
]


PACKS = [pack(
    "historykingdoms", "History of Kingdoms: 三国志", ["steam-4553610"],
    "Windows Steam 4553610，核至正式 1.2.1（2026-11-26）",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("月度首次报告、人才卡生卒年与随机化、选择剧本及 0.5 倍速来自同版实机和更新；独立于光荣三国志及 SEEAT 三国志经典。",),
)]
PACKS[0]['sources'] = SOURCES
