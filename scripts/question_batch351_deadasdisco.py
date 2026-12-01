"""Dead as Disco, Steam early access game, app 3404260."""

from question_authoring import pack, source, three_situations


STEAM = 'https://store.steampowered.com/app/3404260/Dead_as_Disco/?curator_clanid=45946815&l=schinese'
LAUNCH = 'https://store.steampowered.com/news/posts/?enddate=1775752831&feed=steam_community_announcements'
MID = 'https://store.steampowered.com/news/posts/?enddate=1785773186&feed=steam_community_announcements'
DAHLIA = 'https://store.steampowered.com/news/posts/?enddate=1790697656&feed=steam_community_announcements'
NEWS = 'https://steamcommunity.com/app/3404260/allnews/?l=schinese'
PATCH = 'https://store.steampowered.com/news/posts/?enddate=1785773108&feed=steam_community_announcements'

SOURCES = [
    source('DISCO_PC', 'Brain Jar Games Steam 本体 · 亡命迪斯科', STEAM, 'official_store',
           '2026 年 5 月 5 日抢先体验 Windows 应用，查理·迪斯科，解散十年后的演出，节拍和歌单。'),
    source('DISCO_STORY', 'Brain Jar Games · 本篇首发四位巨星', LAUNCH, 'developer',
           'Hemlock 的列车，Arora 是虚拟偶像，Dex 是电子吉他手，Prophet 是说唱制作人，歌舞影像式关卡。'),
    source('DISCO_HOME', 'Brain Jar Games · 安可酒吧和巨星专属页', LAUNCH, 'developer',
           '整修安可酒吧、查理回来的纪念品、巨星能力和技能页。'),
    source('DISCO_PLAY', 'Brain Jar Games · 自由游玩、曲目挑战和我的音乐', LAUNCH, 'developer',
           '无限迪斯科选择多种曲目。朋友和全球成绩，自有曲目及本地自订挑战。'),
    source('DISCO_MID', 'Brain Jar Games · 盛夏更新', MID, 'publisher_update',
           'Maniac (Skate Version) 两种游玩入口，整套衣服与分部件混搭，服装造型及纪念物，挑战和舞步。'),
    source('DISCO_BPM', 'Brain Jar Games · 我的音乐新工具及故事难度', PATCH,
           'publisher_update', '自动 BPM、已有测试工具、故事新增 Intense 难度，须已解锁才能选。'),
    source('DISCO_DAHLIA', 'Brain Jar Games · La Pantera 故事和新歌', DAHLIA, 'publisher_update',
           'Dahlia 的正式关卡含夜店、丛林和火山余景；La Pantera 电台及首领混音，对白和曲目已可用。'),
    source('DISCO_ARENA', 'Brain Jar Games · 场地循环和龙葵', DAHLIA, 'publisher_update',
           '无限迪斯科选择场地及轮换，龙葵和黑曜序曲，战胜 Dahlia 后安可酒吧有支线。'),
    source('DISCO_FALL', 'Brain Jar Games · Fall Beats 已上线公告', NEWS, 'publisher_update',
           '自由游玩与挑战有搜索。我的音乐节拍事件现已实装换场地，安可酒吧可用鼓组随点唱机演奏。'),
    source('DISCO_FALL_MODES', 'Brain Jar Games · 秋季曲目和挑战说明', NEWS, 'publisher_update',
           'Prophet 翻唱可在自由游玩及挑战选，两个新场地有颜色变化，无限波次可比较自己的记录。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('下一场去谁的舞台', '从已开放的巨星舞台比较顺故事、补熟悉的关卡和追音乐。', (
        ('打完 Hemlock 的列车关，你还留了一首时间。去看 Arora 的开场，还是把列车关再打一遍？',
         '去 Arora 的场，想看这位虚拟偶像怎么出场|回列车，曲子已经听顺了，想再打一轮', 's t', 'DISCO_STORY DISCO_PC'),
        ('Dex 和 Prophet 的故事入口都开着。今晚只打一场，你先去听吉他，还是跟着查理找 Prophet？',
         '先点 Dex，那段吉他最想自己玩一遍|先去 Prophet 那一场，想知道两人会说什么', 'a s', 'DISCO_STORY DISCO_PC'),
        ('进 La Pantera 的故事关前，你能原难度看完整场，也能用已解锁的更高难度重打。你今晚点哪个？',
         '按熟悉难度看完整，想留意她那段演出|升难度，想在同一首歌里试试自己卡点稳不稳', 's t', 'DISCO_DAHLIA DISCO_BPM'),
    )),
    ('同一首歌怎么进场', '以具体曲目和入口区分爱听、练手与成绩。', (
        ('Maniac 滑板版在自由游玩和挑战里都找得到。你今晚想自己定场地玩一遍，还是点进挑战看结算？',
         '进自由游玩，想给滑板版配个自己中意的场地|进挑战，同一首歌也想留个能比较的分', 'a k', 'DISCO_MID DISCO_ARENA DISCO_PLAY'),
        ('两版 La Pantera 都解锁了，只来得及打一首。你会再听电台版，还是换成首领混音？',
         '点电台版，想把熟悉那版的节拍接得更稳|点首领混音，想听它在重拍上怎么变化', 't i', 'DISCO_DAHLIA DISCO_PLAY'),
        ('搜到 Prophet 翻唱那首歌后，你会开自由游玩跟着打，还是去它的生存挑战试试能拿多少分？',
         '自由游玩，想顺着这首的节奏多待一会儿|打生存挑战，好奇今天的分能不能超过自己', 'h k', 'DISCO_FALL DISCO_FALL_MODES'),
    )),
    ('安可酒吧先去哪里', '比较回基地时处理人物、音乐和纪念物的顺序。', (
        ('Dahlia 已搬进安可酒吧，点唱机旁也有新歌标记。刚进门，你先去找她，还是先把歌放出来？',
         '先找 Dahlia，想听她以前是怎么来这个酒吧的|先到点唱机，想让这趟回来有个喜欢的背景声', 's h', 'DISCO_ARENA DISCO_FALL'),
        ('酒吧里的新纪念品和新对话同时亮了标。你先去翻新增的纪念品，还是跟人聊？',
         '先看纪念品，想看看酒吧又添了哪件东西|先聊，想接着听查理以前那段乐队的事', 'c s', 'DISCO_HOME DISCO_FALL'),
        ('回安可酒吧时点唱机正响。你会到鼓组坐一会儿，还是往衣柜走，准备下一场的衣服？',
         '去鼓组，想在这儿随手跟几拍|去衣柜，下一首想换成自己挑的上台样子', 'h a', 'DISCO_FALL DISCO_MID'),
    )),
    ('自带歌曲先调哪部分', '区分马上上手、调整对拍和亲自做演出。', (
        ('给《亡命迪斯科》导入了一首自己的歌，自动 BPM 已算好。你先跑一遍，还是先听一小段检查节拍？',
         '先跑一遍，想在游戏里听听顺不顺|先测节拍，想知道提示有没有跟准这一首', 'i f', 'DISCO_PLAY DISCO_BPM'),
        ('自己的歌已经打得顺了。你会先在节拍编辑里加一次换场地，还是保留同一场地重打？',
         '加一次换场地，想试试副歌进来时画面变掉|保留这场地，想把刚才没跟上的几拍接好', 'b t', 'DISCO_PLAY DISCO_FALL'),
        ('自定义列表已经有几首导进来的歌。你先把熟悉的一首做成挑战，还是导入另一首没在游戏里听过的？',
         '做成挑战，想把这首歌玩成自己排的一场|再进一首，好奇那首换到游戏里能不能跟上', 'b w', 'DISCO_PLAY DISCO_BPM DISCO_FALL'),
    )),
    ('不同舞台怎么轮着播', '场地列表牵涉美术偏好、注意力和主动编排。', (
        ('给无限迪斯科排场地时，你会只留龙葵夜店，还是把黑曜序曲也加进轮换？',
         '只留龙葵，想从头到尾保住那片灯光和植物|加黑曜序曲，想在一场里看到画面明显换一次', 'a b', 'DISCO_ARENA'),
        ('秋季新增的场地有颜色变体。重打同一首歌，你会换一套颜色看效果，还是留原样让自己专心听拍？',
         '换色，想看看这一段灯光换了会是什么感觉|留原样，这次想多听清楚几个进拍点', 'a t', 'DISCO_FALL_MODES DISCO_PLAY'),
        ('刚解锁一座舞台，你会先把它单独放进自由游玩，还是加进原有轮换里等它出现？',
         '先单独用一场，想看完这座舞台是什么样|加进轮换，喜欢打到一半才碰上它', 'a i', 'DISCO_ARENA DISCO_FALL_MODES'),
    )),
    ('能力页和上台之前怎么选', '用查理的成长和演出分开试新体验、保留熟悉配置。', (
        ('刚赢了 Dahlia，技能页多了幻影舞步这条线。下一首你会带它试一次，还是保留刚用顺的能力？',
         '带新的，想看看幻影留在场上时演出是什么样|先留原来的，这次想把已经踩熟的拍接得更齐', 'b t', 'DISCO_DAHLIA DISCO_HOME'),
        ('解锁一个巨星的能力后，安可酒吧还有他的纪念品可看。你先点技能页，还是去找纪念品？',
         '看技能页，想知道查理能学对方哪部分|去看纪念品，想补上那个人在乐队里的故事', 'g s', 'DISCO_HOME DISCO_FALL'),
        ('故事关已经用 Amped 过了一遍。下次回来，你想开已解锁的 Intense，还是保留难度换个能力再试？',
         '开 Intense，想用熟的办法摸摸新的节奏|换个能力，先看同一幕能变成什么样', 't b', 'DISCO_BPM DISCO_HOME'),
    )),
    ('查理上台穿什么', '在不同造型组成、图鉴和实际看演出之间选择。', (
        ('Summer Flames 和 Vice Wave 都解锁了。下场演出，你给查理穿成一整套，还是混搭眼镜和衣服？',
         '穿一整套，喜欢整个人看起来是同一个主题|拆开来搭，想看两套里喜欢的部分能不能凑到一起', 'a b', 'DISCO_MID'),
        ('新解锁的是 Vacay Vibes 的鼓棒。你会只给查理换鼓棒，还是顺便把整身上台造型重新挑一遍？',
         '先换鼓棒，这个新细节在舞台上看得出来就够了|重挑整身，想跟第一次上这座舞台的样子有点变化', 'a i', 'DISCO_MID'),
        ('纪念品和服装各有一个新的标记。开下一场前，你先给查理换件衣服，还是去看酒吧多了什么？',
         '先换衣服，想带个新样子上台听歌|先看纪念品，每次添一件都会想去看看它摆在哪里', 'a c', 'DISCO_MID DISCO_FALL'),
    )),
    ('熟歌再打一场想试什么', '重新进入曲目时比较自己的记录、探索不同设置和无压力游玩。', (
        ('无限迪斯科同一首已经玩过三回。第四回你会继续冲自己的最高波次，还是换一首没试过的？',
         '再打原曲，想把这回能撑过的波数往前推一点|换一首，想听听新的节奏会让我怎么打', 'k w', 'DISCO_FALL_MODES DISCO_PLAY'),
        ('刚过 Boogie Beach Bash，列表还有 Dance Party。你会先把旧挑战再练一轮，还是先打开新挑战？',
         '重打旧的，想把刚才断掉的那段连起来|进新挑战，更想知道两个活动怎么玩起来不一样', 't w', 'DISCO_MID DISCO_PLAY'),
        ('时间只剩一首歌。你想打开歌单搜一首自己最常打的，还是在挑战列表挑一个还没写上成绩的？',
         '开熟歌，玩完这个晚上就差这一场|打新挑战，想让记录表多一个实际成绩', 'h q', 'DISCO_FALL DISCO_PLAY'),
    )),
    ('演出最记得哪一段', '区分灯光影像、曲目和角色剧情留下的印象。', (
        ('回想 Dahlia 那段演出，你最先想起的是西语钢琴带进来的拍子，还是台上从夜店一路变到火山的画面？',
         '钢琴拍子，过几天还能在脑子里把那段哼出来|换景，想起夜店灯一消失以后是什么样', 'f a', 'DISCO_DAHLIA'),
        ('Hemlock 那场结束后，你记住的是列车一路跑的舞台，还是退场后查理和昔日队友这层关系？',
         '列车，这种配着歌在车顶演出最难忘|他们的关系，想知道查理还会怎么面对其他人', 'a s', 'DISCO_STORY DISCO_PC'),
        ('说起 Arora 与 Dex 的故事关，你更记得他们是什么样的偶像，还是这两场各自的舞台声音？',
         '记得他们的身份，先想到这场演出是谁在做|记得进场的声音，两段放在一起很好分', 'r a', 'DISCO_STORY DISCO_PC'),
    )),
    ('为什么会回到安可酒吧', '区分待在一个地方、发现过去与观察收藏累积。', (
        ('进度带来新的音箱后，点唱机的声音传遍了安可酒吧。你最喜欢四处走着听，还是看见酒吧确实又变了一点？',
         '边走边听，最喜欢这里像个能多坐一会儿的地方|看见变化，玩完几场回来就能看出自己做了什么', 'h g', 'DISCO_DAHLIA DISCO_HOME'),
        ('Dahlia 回酒吧后有一串新对话。回想你继续找她聊天，主要是想知道她的过去，还是想让查理这个乐队显得更完整？',
         '想知道她以前在这里做什么，她让我对这间酒吧也更好奇|想看到乐队重新有联系，我更在意今后这些人会怎样相处', 's o', 'DISCO_DAHLIA DISCO_HOME'),
        ('当纪念品越来越多，你更高兴现在能看见自己玩过的内容，还是想顺着这些东西拼起查理回来的原因？',
         '高兴看见积累，老东西放到一起就能想起打过哪些场|想接着拼故事，摆出来以后还有一段话想弄懂', 'c s', 'DISCO_HOME DISCO_PC'),
    )),
    ('音乐随动作变化时的感觉', '从编辑、练习和自由游玩观察吸引力。', (
        ('自己的歌第一次在副歌点准确换了场。更让你满意的是那个对齐的瞬间，还是发现可以自己编下一场？',
         '对上的一瞬间，耳朵听到和眼睛看到刚好一起变|还可以自己编，已经开始想下一首怎么安排', 'f b', 'DISCO_FALL DISCO_PLAY'),
        ('打一首歌逐渐能踩上更多拍。你更在意后来分数涨了，还是觉得这首歌比刚开始听着顺多了？',
         '更想看分数，能跟上一遍的成果有东西可比较|更记得顺起来的时候，手上开始能跟住节奏', 'k f', 'DISCO_PC DISCO_PLAY'),
        ('无限迪斯科添进新曲目后，你再次回来更多是为了重新找一首适合自己的歌，还是把常玩的曲目打得更顺？',
         '为了找新曲，喜欢从陌生的节奏开始|为了熟曲，有时比上一回多接上两拍就够开心', 'w t', 'DISCO_PLAY DISCO_FALL_MODES'),
    )),
    ('结算以后最想留住什么', '不同的是一场演出的价值来自哪里。', (
        ('一场挑战分数不错，但你最喜欢的一幕恰好是自由游玩的舞台换景。以后谈到这一晚，哪件事会先想到？',
         '挑战那次分数，记得终于把熟曲带到了一个新成绩|换景那一下，音乐和场地正好变在一起', 'k a', 'DISCO_FALL DISCO_PLAY DISCO_ARENA'),
        ('安可酒吧多了一首点唱机曲目，你更喜欢把它留在酒吧听，还是回无限迪斯科再完整打一遍？',
         '留酒吧听，我喜欢它在这里不用管结算的感觉|再打一次，游戏里跟着拍走才是这首歌最有意思的时候', 'h f', 'DISCO_FALL DISCO_PLAY'),
        ('重新翻查理的服装和自订歌单，你更想记住给他搭好的上台样子，还是想记住自己做成的那套曲目挑战？',
         '上台样子，配好衣服后每场都觉得这是我的查理|自己做的挑战，像把喜欢的音乐改成了一段能玩的演出', 'a b', 'DISCO_MID DISCO_PLAY'),
    )),
]


PACKS = [pack(
    'deadasdiscopc', '亡命迪斯科（抢先体验）', ['steam-3404260'],
    'Brain Jar Games Windows 抢先体验本体，含已发布故事、无限迪斯科、我的音乐和安可酒吧，截至 2026-12-01。',
    [three_situations(number, topic, purpose, *variants)
     for number, (topic, purpose, variants) in enumerate(SCENES, 1)],
    notes=(
        '未玩过较新的巨星、挑战或自带歌曲可换题。知名音乐和角色名只作定位，不引用歌词或对话。',
        '暂不纳入路线图的联机、照片、回放、正式结局，也不采用演示版独有内容。',
    ),
)]
PACKS[0]['sources'] = SOURCES
