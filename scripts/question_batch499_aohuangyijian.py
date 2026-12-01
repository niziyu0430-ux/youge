"""流一心傲皇忆剑诀 Steam 原版专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("AHY_store", "流一心傲皇忆剑诀 Windows 本体",
           "https://store.steampowered.com/app/997270/?l=schinese",
           "official_store", "每年比武会、招募、关系、属性点、衰老、凌烟阁、轮回镜、升官领赏和自动存档。"),
    source("AHY_news", "原版官方补丁新闻",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=997270&count=40&maxlength=3000",
           "official_update", "2417769111327161405 的 V1.25d 重玩可跳剧情；2465065785294881450 另列 AoHuang2 开发，只用于区分。"),
    source("AHY_front", "官方阮士波主界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/997270/ss_fe27a0f6ef45cb6c84de71cb7e888014a167b20b.1920x1080.jpg?t=1546646080",
           "official_store", "阮士波国号、平民身份、年份月份、凌烟阁、比武日程、背包、圣旨、排行榜。"),
    source("AHY_edict", "官方圣旨和领取界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/997270/ss_345500e975a7a99589f6e6a9d4befced980397f2.1920x1080.jpg?t=1546646080",
           "official_store", "卷轴剧情、领旨、达到伍长及领赏入口。"),
    source("AHY_ladder", "官方列国排行榜",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/997270/ss_1fdf306dd4b1eedb7d60f42e1a1be623d271a21b.1920x1080.jpg?t=1546646080",
           "official_store", "平民组、相邻名次、积分、标记和搜索图标。"),
    source("AHY_market", "官方万国商会商品列表",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/997270/ss_17dfa53c4cfaddb548080b6732c723ca7ad1c5cb.1920x1080.jpg?t=1546646080",
           "official_store", "冰极仙芝、武者戒指、金麟项链、元宝和购买选项；限游戏内。"),
    source("AHY_figure", "官方武将详情与加点",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/997270/ss_53058d363c5bf07019c0dec6b2ce2b4dcbe944f7.1920x1080.jpg?t=1546646080",
           "official_store", "柳淳风的人物年龄、年俸、点数、装备、关系和生平故事。"),
    source("AHY_relations", "官方武将关系菜单",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/997270/ss_cd9a54867b95421eaf7aa81bdecad86bb3c1f904.1920x1080.jpg?t=1546646080",
           "official_store", "夫妻、兄弟、兄妹与姐妹等建议及暂不继续；只问友谊和亲属关系。"),
    source("AHY_recruit", "官方招募及年俸窗口",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/997270/ss_a1c8783bcebffcee92646b37ce793ddc317ccc42.1920x1080.jpg?t=1546646080",
           "official_store", "武将星级、年龄和游戏内年俸，确认/取消。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("edict", "阮士波领旨", (
        ("阮士波还是平民，第一次打开圣旨卷轴你会怎么做？",
         "把卷轴上的故事读完|领完旨就去看武将名册", "s q", "AHY_front AHY_edict AHY_store"),
        ("升到伍长，圣旨上能领赏了。你接下来最想做什么？",
         "先领赏看看拿到什么宝物|先看排行榜里自己的新组别", "c k", "AHY_edict AHY_ladder AHY_store"),
        ("圣旨刚打开但你只有一会儿时间，这次先看哪项？",
         "读清楚朝廷给的新目标|确认已经有哪项奖励可领", "q g", "AHY_edict AHY_store"),
    )),
    ("team", "武将年俸取舍", (
        ("招募窗写着一笔年俸，你会在确认前先看什么？",
         "这位武将的资料和年龄|现有队伍能不能再负担一份年俸", "c y", "AHY_recruit AHY_figure"),
        ("新的招募和维持老队伍之间，你当前会怎么选？",
         "先交年俸招一位没用过的人|保留之前熟起来的组合", "i h", "AHY_recruit AHY_store"),
        ("招募这位以前不认识的武将，你想先翻哪块？",
         "看看武将生平和出身|核对他能补队伍的哪项数值", "s b", "AHY_figure AHY_recruit"),
    )),
    ("points", "每轮属性分配", (
        ("比武大会结束发了属性点，你会先怎么分？",
         "先补常用角色的一项短板|集中加一项，做一个特点鲜明的角色", "y b", "AHY_store AHY_figure"),
        ("柳淳风的分配页开着，你准备先动几点？",
         "先加一点，看看数字怎么变|想好方向后把剩余点数一次分完", "f b", "AHY_figure"),
        ("刚有一轮新点数，你先花在哪个人身上？",
         "先继续养一直用的人|给刚收进来的新人补一项", "g i", "AHY_store AHY_figure"),
    )),
    ("score", "列国排行榜", (
        ("年度比武还剩一次，你打开排行榜先确认什么？",
         "自己离前两名还有多远|再看看与我同组的几个人", "k p", "AHY_ladder AHY_store"),
        ("积分相同却排在不同位置，你想先干什么？",
         "逐行对照自己的名次变化|回武将页做完这一轮的成长", "f g", "AHY_ladder AHY_figure AHY_store"),
        ("知道本组快到结算日，你会先看比武日程还是现有排名？",
         "看日程还剩几场|记住排行榜上的现有名次", "y k", "AHY_front AHY_ladder AHY_store"),
    )),
    ("market", "万国商会和包裹", (
        ("万国商会上有冰极仙芝和金麟项链，你先看哪件？",
         "看仙芝的道具说明|核对项链能补哪项属性", "p b", "AHY_market"),
        ("元宝够买一件游戏物品，你打算先用它在哪？",
         "给常用角色换一件装备|留着下次招募要付的年俸", "g y", "AHY_market AHY_recruit"),
        ("从背包转到万国商会，你更想找什么？",
         "找一件以前没见过的物品|给原队伍补缺的成长材料", "c b", "AHY_front AHY_market AHY_store"),
    )),
    ("relations", "武将友谊和角色故事", (
        ("武将关系菜单问要不要结拜，你对常用武将会怎么选？",
         "想给两位安排一段结拜关系|先回去读武将的生平故事", "r s", "AHY_relations AHY_figure"),
        ("新来的同伴能建立兄妹关系，你会安排还是先看看？",
         "给这个队伍加一段亲属设定|按眼下的名单继续玩", "r h", "AHY_relations"),
        ("人物页的关系与装备都能改，你这次先打开哪一个？",
         "先做两人的结伴选择|先整理手边装备", "r b", "AHY_relations AHY_figure"),
    )),
    ("retire", "凌烟阁和归隐", (
        ("陪了几年的武将要归隐，你会把他留在凌烟阁吗？",
         "让他进入凌烟阁作纪念|先把这位武将的生平读一遍", "r s", "AHY_store AHY_front AHY_figure"),
        ("看到两位武将都上了年纪，你在哪处收尾？",
         "先去凌烟阁看过去的人|先回招募页为下一年做准备", "h y", "AHY_store AHY_front AHY_recruit"),
        ("下一次年度比武前有武将退休，你会先做什么？",
         "去留好这一位的凌烟阁记录|从新一代武将中挑一位补进来", "s c", "AHY_store AHY_front AHY_recruit"),
    )),
    ("mirror", "轮回镜与继续一局", (
        ("阮士波年纪大了，轮回镜就在背包里。你现在用吗？",
         "现在续年轻的角色成长|留着，先看看继续当前年纪能走多久", "g i", "AHY_store AHY_front"),
        ("角色数值随年龄变了，你更想先做什么？",
         "先去看轮回镜这一项道具|重新盘点队伍里其他武将", "g y", "AHY_store AHY_figure"),
        ("面对已经养了多年的阮士波，你更愿怎样继续？",
         "用轮回镜保留熟悉的人玩下去|照现在的人物年岁继续把故事看完", "h s", "AHY_store"),
    )),
    ("pref", "比武与晋级回顾", (
        ("想起那次从平民往上升，你记得最清楚的是什么？",
         "看见列国榜名次往上走|圣旨页出现了能领的赏物", "k c", "AHY_ladder AHY_edict"),
        ("过完几个游戏年，你最愿意回顾哪个进度？",
         "每轮武将得到点数的养成|队伍在列国榜跨过的组别", "g k", "AHY_store AHY_ladder"),
        ("排行榜里常有几个国家同屏，你过去最常留意什么？",
         "自己组的名次|参赛人物在不同年纪的变化", "k r", "AHY_ladder AHY_store"),
    )),
    ("scene", "立绘与界面回顾", (
        ("如果只能留一张图，你会选哪张记住傲皇忆剑诀？",
         "有卷轴和蓝色背景的圣旨页|瀑布旁能走进几处菜单的主界面", "a w", "AHY_edict AHY_front"),
        ("万国商会和武将详情，你最容易记得哪种画面？",
         "冰极仙芝放在商品小格里|同一页有星、年龄和属性点", "c y", "AHY_market AHY_figure"),
        ("想起老队伍，你最愿再翻哪个地方？",
         "凌烟阁看看留了哪些人|回武将页读未看完的生平", "r s", "AHY_front AHY_store AHY_figure"),
    )),
    ("restart", "重玩与自动存档", (
        ("重看开局的体验，你更愿怎么做？",
         "继续原自动存档的一段故事|准备好后重开，看其他开局走向", "h i", "AHY_store"),
        ("1.25d 重玩能跳过剧情后，你最想试哪种节奏？",
         "跳过已经熟的对白直接去养队伍|保留开场对白重新走一遍", "t s", "AHY_news AHY_store"),
        ("回想玩了好几个年度，你重开后更想先换什么？",
         "给常用武将换种属性分配|换一批以前没招过的人", "b c", "AHY_store AHY_figure AHY_recruit"),
    )),
    ("connections", "队伍成长回顾", (
        ("哪件事最能让你一下想起自己玩的那一局？",
         "按喜好配好的几个武将属性|结拜后一直用到归隐的同伴", "b r", "AHY_relations AHY_figure AHY_store"),
        ("你最舍不得那段旧存档的哪一项进度？",
         "凌烟阁里记下的几个人|已经养熟的队伍属性和装备", "r g", "AHY_store AHY_front AHY_figure"),
        ("如果只再玩一个晚上，你会优先做什么？",
         "继续一段阮士波的年代和故事|回商会和队伍里调整自己的养成", "s b", "AHY_front AHY_market AHY_figure"),
    )),
]


PACKS = [pack(
    "aohuangyijian", "傲皇忆剑诀", ["steam-997270"],
    "Steam 997270 Windows 原版（2018），核至 1.25d；与后续 AoHuang2 开发公告区分",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("原版圣旨、万国商会、武将年俸、比武积分、关系和凌烟阁。使用原版官方实机与游戏内个人选择，不引入开发中的后续作品。",),
)]
PACKS[0]['sources'] = SOURCES
