"""挂机吧三国原生 Windows 竖屏版本问卷。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("IDSG_store", "Three Kingdoms Games Limited 简中 Steam 本体",
           "https://store.steampowered.com/app/5075090/?l=schinese",
           "official_store", "原名天天三国、PC 竖屏、离线奖励、技能羁绊、换星、日常任务与剧情。"),
    source("IDSG_three", "官方刘关张 Q 版插画",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5075090/333b93f51da813a553042b162ee45088d2309005/ss_333b93f51da813a553042b162ee45088d2309005.1920x1080.jpg?t=1793246284",
           "official_store", "耳机和浅灰衣服人物、不同人物的夸张动作；只用于整体人物画风。"),
    source("IDSG_roster", "官方竖屏卡牌及游戏画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5075090/294f895ae2adf619a6e06e3e7cab21d956f20e16/ss_294f895ae2adf619a6e06e3e7cab21d956f20e16.1920x1080.jpg?t=1793246284",
           "official_store", "河边地图、Q 版阵列、下方多张角色卡和数量提示。"),
    source("IDSG_idle", "官方放置场景及奖励界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5075090/e01b6036ccfc263e1ff3c63a3f6cb28d8434ed3e/ss_e01b6036ccfc263e1ff3c63a3f6cb28d8434ed3e.1920x1080.jpg?t=1793246284",
           "official_store", "竖屏河岸、关卡小格、离线所得四格与角色造型。"),
    source("IDSG_museum", "官方旷世神兵画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5075090/cd16c8738bac0be81812cb1dfe83dd19847abd57/ss_cd16c8738bac0be81812cb1dfe83dd19847abd57.1920x1080.jpg?t=1793246284",
           "official_store", "游历三国、装备卡面和并列的成长地图；不采用未确认的商店词。"),
    source("IDSG_map", "官方董卓主题界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5075090/3f3d5b0e819e595e541da9f72bd45b0e2dbf9fd3/ss_3f3d5b0e819e595e541da9f72bd45b0e2dbf9fd3.1920x1080.jpg?t=1793246284",
           "official_store", "董卓的夸张画风、路线上一系列关卡与游戏任务列表，仅用于专题画面及任务读法。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("offline", "竖屏离线回收", (
        ("打开窄窗看到离线带回的几格东西，你先看什么？",
         "查有没有新装备|先看存了多少成长材料", "c y", "IDSG_idle IDSG_store"),
        ("结算窗能收下也能先多看会儿，你习惯怎么处理？",
         "看清每格的东西再收|收完就回原本在玩的章节", "p q", "IDSG_idle"),
        ("几天没上线，放置奖励堆了不少。接下来先做啥？",
         "拿材料补一个常用人物|先翻任务看看哪一件没做", "g q", "IDSG_idle IDSG_store"),
    )),
    ("stars", "赵云阿斗与曹家卡", (
        ("手头能先培养一张卡，你选低星赵云还是先养高星阿斗？",
         "先试赵云和现有人的羁绊|先把阿斗的优势培养出来", "b g", "IDSG_store"),
        ("当前卡册既有曹操曹丕，也有蜀方两张熟卡，你先核对哪组？",
         "看曹家父子各自的技能|查赵云和阿斗能不能配出缘分", "p b", "IDSG_store"),
        ("新拿到一张熟面孔但星级低，你会先试什么？",
         "试着放进已有阵容看合不合|先养已经上星的那张卡", "i g", "IDSG_store"),
    )),
    ("map_path", "竖屏河边地图", (
        ("地图上到河边刚出一个关卡图标，你先点进去还是接着看图？",
         "打开眼前这一个关卡|把河另一边也先认一遍", "q w", "IDSG_roster IDSG_idle"),
        ("竖屏地图往下还能滑，你打算先看哪里？",
         "顺着地图找没见过的关|回头找目前正在走的进度点", "w q", "IDSG_idle"),
        ("开完河边地图却得离开，最后一眼你会留给哪块？",
         "地图上回来的路线|结束前收一下放置所得", "w g", "IDSG_idle IDSG_roster"),
    )),
    ("keepsakes", "旷世神兵卡面", (
        ("游历带回新装备，你先比属性还是看图案？",
         "翻卡片说明作比较|看看以前没见过的装备长相", "p a", "IDSG_museum IDSG_store"),
        ("回收离线所得后，你只打算整理一项成长。",
         "先换常用角色的装备|先打开技能或升星页看看", "b g", "IDSG_store IDSG_idle IDSG_museum"),
        ("收集页还缺一个装备图标，你今天怎么分配时间？",
         "继续游历找没见过的那一张|先把手里已有的装备整理好", "c y", "IDSG_museum IDSG_idle"),
    )),
    ("lines", "放置与剧情选择", (
        ("桃园结义的剧情和挂机结算都能先看，你点哪一个？",
         "先走几段桃园的对白|先收放置东西，把成长处理完", "s y", "IDSG_store IDSG_idle"),
        ("玩到赤壁那段时，你更想赶进度还是慢慢看？",
         "读这版 Q 版人物说的话|打完普通任务再回来补故事", "s q", "IDSG_store"),
        ("从董卓主题画面出来，你下一个最想看哪处？",
         "再翻一眼人物夸张的造型|回普通任务继续进度", "a q", "IDSG_map IDSG_store"),
    )),
    ("idle_party", "下栏的角色卡", (
        ("进了竖屏阵容页，底下几张卡都熟，你要从哪改？",
         "换一张之前没放过的卡|先整理当前角色的技能和装备", "i y", "IDSG_roster IDSG_store"),
        ("摆上去的一组 Q 版人物和手边名册不同，你会怎么比较？",
         "先看这几个都是什么阵营|先看有没有凑成想要的羁绊", "p b", "IDSG_roster IDSG_store"),
        ("介绍能看到人物背后的故事，你更想用哪一位开始？",
         "从阵容里取一个熟人来读|选名册中新见到的角色", "r w", "IDSG_store IDSG_roster"),
    )),
    ("routine", "日常和成长", (
        ("只上线十分钟，你在日常和角色养成之间选哪个？",
         "把当前日常先做清|用离线所得给一位人物升一项", "q g", "IDSG_store IDSG_idle"),
        ("关游戏前想收个尾，你更愿意完成什么？",
         "给已有角色把装备栏理顺|看看日常任务现在停在哪", "y q", "IDSG_store"),
        ("进来发现任务栏有几项还亮着，你会先做啥？",
         "沿任务列表挑一件能收尾的|先检查用来过关的人准备怎样", "q b", "IDSG_store IDSG_map"),
    )),
    ("allies", "还有时间是自己玩或进公会", (
        ("个人章节和公会里都还有事，你会先做哪边？",
         "沿自己存着的剧情走一段|先进公会看有没有人一起玩", "s o", "IDSG_store"),
        ("有人邀请一起玩团队副本，你今晚正想整理角色。",
         "先和人约好一起玩|把原先准备的升星做完", "o g", "IDSG_store"),
        ("想试一个新角色，你通常在哪先试？",
         "自己打一个熟章节看反馈|找能一起玩的伙伴看看配合", "f o", "IDSG_store IDSG_roster"),
    )),
    ("style", "人物画风回顾", (
        ("哪种画面最让你想起挂机吧三国？",
         "刘关张画成夸张的小人|河边小地图铺满一格格关卡", "a w", "IDSG_three IDSG_idle"),
        ("想到 Q 版三国角色，哪个画面你最常记住？",
         "人物表情和衣服的小细节|窄窗底栏好几张卡排一起", "a c", "IDSG_three IDSG_roster"),
        ("看到董卓主题画面，你最记得哪处？",
         "董卓很夸张的大头像|旁边一条条任务与关卡的排法", "a y", "IDSG_map"),
    )),
    ("craft", "装备成长偏好回顾", (
        ("几天下来，最容易让你记住的是哪种成长？",
         "终于出了装备页一张空缺的卡|陪常用人物从低星升起来", "c g", "IDSG_museum IDSG_store"),
        ("你最习惯回看的养成记录是什么？",
         "技能和羁绊有没有新的变化|收到了哪些从未见过的装备", "b c", "IDSG_store IDSG_museum"),
        ("如果要再选一张图留下，你会截哪一张？",
         "新亮出来的装备卡面|几个常用人物在一排的样子", "a r", "IDSG_museum IDSG_roster"),
    )),
    ("schedule", "碎片时间回顾", (
        ("每次打开挂机界面，最先期待什么？",
         "回来就看到慢慢攒好的几个奖励|还能继续上次河边的小章节", "g q", "IDSG_idle"),
        ("哪种短时间最像你平时的玩法？",
         "领了放置产出后整理人物|只进来读一小段三国剧情", "y s", "IDSG_store IDSG_idle"),
        ("临下线通常想给自己留哪种进度？",
         "有一张熟卡下次会继续养|记清下一次要去哪个关卡", "g q", "IDSG_store IDSG_idle"),
    )),
    ("recall", "名册和故事记忆", (
        ("说到这作的三国人物，你更记得哪组？",
         "赵云阿斗一高一低的星级取舍|刘关张插画里熟面孔的表情", "b a", "IDSG_store IDSG_three"),
        ("翻过几个原剧情章节，你最想重看哪种片段？",
         "桃园三人的 Q 版对白|赤壁里的角色新演法", "r s", "IDSG_store"),
        ("如果再玩一晚，你想先从哪条线接？",
         "把以前不知道的专属故事读完|拿离线材料养一位想补的角色", "s g", "IDSG_store IDSG_idle"),
    )),
]


PACKS = [pack(
    "idlesanguo", "挂机吧三国", ["steam-5075090"],
    "Steam Windows 5075090，Three Kingdoms Games Limited，2026-09-04 正式客户端",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("采用原生 PC 窄窗的放置、Q 版剧情和养成。题面保留普通长线内容，限时福利及消费不计入。",),
)]
PACKS[0]['sources'] = SOURCES
