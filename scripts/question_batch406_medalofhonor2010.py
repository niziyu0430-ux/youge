"""《荣誉勋章》（2010）Windows 单人战役专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source('MOH2010_PC', 'Steam 本体 47790 与玩家常用中文名',
           'https://store.steampowered.com/app/47790/Medal_of_Honor/?curator_clanid=34633900&l=schinese', 'official_store',
           '2010 年 Windows 独立本体、繁中支持、简中玩家使用“荣誉勋章2010”。'),
    source('MOH2010_EA', 'EA 官方繁中《榮譽勳章》商品页',
           'https://www.ea.com/zh-hant/games/medal-of-honor/medal-of-honor', 'official_product',
           '榮譽勳章主产品正式发行年份及 Windows 原生版本。'),
    source('MOH2010_PLOT', 'EA 2010 年发行公告与故事说明',
           'https://news.ea.com/press-releases/press-releases-details/2010/EA-Announces-Medal-of-Honor-Returns-to-Battle-on-October-12-2010/default.aspx', 'developer',
           'EA Los Angeles 单人战役由多个虚构人物看阿富汗山谷里的事件。'),
    source('MOH2010_MAN', 'EA《Medal of Honor》Windows 标准版手册',
           'https://eaassets-a.akamaihd.net/eahelp/manuals/medal-of-honor-2010-manuals_PC.pdf', 'official_product',
           '战役难度、章节、继续、途中检查点、字幕及音乐、对话与效果独立音量。'),
    source('MOH2010_FOOTAGE', '2010 PC 本体所有章节与完整过场记录',
           'https://www.youtube.com/watch?v=PlhtLZ34gUU', 'gameplay',
           'First In、Breaking Bagram、Running with Wolves、Gunfighters、Rescue the Rescuers 与结尾镜头。'),
    source('MOH2010_PLAY2', '2010 年《荣誉勋章》单人完整流程时间轴',
           'https://www.youtube.com/watch?v=d9c6fNWE2KY', 'gameplay',
           'Rabbit、Mother、Dusty 等游戏人物、章间视角交替、四轮车飞驰与山区环境。'),
    source('MOH2010_TRAILER', 'EA 官方 Leave a Message 预告',
           'https://www.youtube.com/watch?v=nQoJR893uhM', 'developer',
           '直升机里的私人语音、沙希果德山谷，以及对早期系列画面的致意。'),
    source('MOH2010_OST', 'EA 正式发行的 2010 年原声专辑',
           'https://music.apple.com/us/album/medal-of-honor-ea-games-soundtrack/1517785778', 'developer',
           'Ramin Djawadi 的游戏原声及曲目与单人场景配合。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('entry', '在战役的具体起点取舍故事连续性和体验方式。', (
        ('《First In》要开了。先设自己稳得住的难度，还是用默认难度直接跟着 Rabbit？', '先挑个熟悉的难度|用默认档直接进去', 'h w', 'MOH2010_MAN MOH2010_FOOTAGE'),
        ('跟 Mother 去巴格拉姆前，你会先打开字幕认人，还是直接进入下一章？', '先开字幕，把同伴认清|直接接下一章', 's f', 'MOH2010_MAN MOH2010_FOOTAGE'),
        ('隔一周回来，当前进度在《Breaking Bagram》。你直接继续，还是回放第一章？', '从原有进度继续|从 First In 找回前情', 'q s', 'MOH2010_MAN MOH2010_FOOTAGE'),
    )),
    ('sights', '在不同气氛的关卡画面中选择停留或继续。', (
        ('第一章到了夜里的街巷。你会停下来看看灯光，还是跟着 Mother 往前？', '停一下看这条夜街|跟上前面的 Mother', 'a q', 'MOH2010_FOOTAGE MOH2010_PLAY2'),
        ('从四轮车下来，山谷能多看几眼。你会看看周围，还是接着跟队？', '看看那片山谷的地形画面|沿关卡继续往前', 'w f', 'MOH2010_FOOTAGE MOH2010_PLAY2'),
        ('重开《Gunfighters》，你想留意山谷换成空中视角，还是先看清陆地视角没讲到的事？', '留意从上空看过去的景色|把这章和地面剧情连起来', 'a p', 'MOH2010_FOOTAGE MOH2010_PLOT'),
    )),
    ('ear', '从菜单做声音与画面取舍。', (
        ('一进第一章就觉得对白太轻。你会把对话调高，还是打开字幕保留原来音量？', '先把对话调响一点|开字幕，原声比例不动', 'f a', 'MOH2010_MAN MOH2010_FOOTAGE'),
        ('《Running with Wolves》那段路的声音有点挤。你想先听清山路声，还是把配乐留足？', '把音乐压低，听路上的声音|保留原来的配乐比例', 'w a', 'MOH2010_MAN MOH2010_OST MOH2010_FOOTAGE'),
        ('结尾过场听漏几句，再看时你把对白抬高，还是先开字幕听原配音？', '先调高对话音量|保留配音感觉，用字幕补', 'f s', 'MOH2010_MAN MOH2010_FOOTAGE'),
    )),
    ('chapter', '在重玩、当前剧情与停在检查点之间安排时间。', (
        ('到巴格拉姆时刚过一个检查点。只剩一会儿，你想多走一点还是在这儿收？', '再往下看一段|留在刚存好的地方', 'q h', 'MOH2010_MAN MOH2010_FOOTAGE'),
        ('重新玩过《First In》，还有时间。接第二章，还是跳到想重看的四轮车一章？', '接着看巴格拉姆的故事|回到记得最清的四轮车段', 's f', 'MOH2010_MAN MOH2010_FOOTAGE'),
        ('已经看完 Rabbit 的结局。再开单人战役，你想顺着故事走，还是只回去看几段？', '回第一章按故事顺序看|按章节选最想重看的地方', 's q', 'MOH2010_MAN MOH2010_FOOTAGE'),
    )),
    ('learning', '在相同章节与难度菜单决定熟悉感、压力或连续性。', (
        ('第一章熟了，下次从巴格拉姆重新开，你会保留常用难度，还是试高一档？', '用原来那档，把剧情接起来|试一档还没玩惯的难度', 'h t', 'MOH2010_MAN MOH2010_FOOTAGE'),
        ('四轮车那段开得不顺，过关后你想按章节重跑一次，还是接下一段剧情？', '先把这段四轮车开顺|沿着战役顺序看下去', 't s', 'MOH2010_MAN MOH2010_PLAY2'),
        ('最后一章读回检查点好几次。今晚继续磨这一章，还是下次专门留时间回来？', '现在继续，记得刚才哪里卡住|下回留一段完整时间再来', 't h', 'MOH2010_MAN MOH2010_FOOTAGE'),
    )),
    ('perspective', '在多主角结构中选取先关注谁的视角。', (
        ('镜头从 Rabbit 换到 Dusty 那组。你会留意新搭档怎么说话，还是先把两组的时间线对上？', '先听这组人之间的对话|先把两组人的经历对起来', 'o p', 'MOH2010_PLOT MOH2010_PLAY2'),
        ('连打几章后有点分不清名字。回到前几章时，你会先听绰号，还是看视角换到哪里？', '对字幕里的绰号，把人认全|留意章节换到了哪一个人', 'c r', 'MOH2010_MAN MOH2010_FOOTAGE'),
        ('讲给朋友听时，你准备从 Rabbit 和 Mother 开始，还是讲游戏怎样在几组人间切换？', '从 Rabbit 认识 Mother 的经历讲|从几组视角怎么拼起来讲', 'r p', 'MOH2010_PLOT MOH2010_FOOTAGE'),
    )),
    ('route', '在已玩过的场景里选择环境、声音或人物。', (
        ('巴格拉姆那章回放，你会先看跑道边的远景，还是把注意力放在队友说话上？', '看看那片空地的远景|把这一章的对话听清', 'a s', 'MOH2010_FOOTAGE'),
        ('轮到四轮车进山，想顺路多看几个山坡，还是一口气走完这章？', '抬眼多看看路边山坡|跟着章里的节奏一路过', 'w q', 'MOH2010_FOOTAGE'),
        ('两段都想回看。今晚回山间那章听配乐，还是看最后一章两组人终于碰面？', '回山间关卡听配乐|回结尾看两组人碰面', 'a r', 'MOH2010_FOOTAGE MOH2010_OST'),
    )),
    ('share', '从亲身玩过的段落中挑一个能传达体验的实例。', (
        ('朋友第一次看你玩 2010 版。你会给他看夜街开场，还是那段空中看山谷？', '放 First In 的开场|放 Gunfighters 的山谷景色', 's a', 'MOH2010_FOOTAGE MOH2010_PLOT'),
        ('朋友来家里轮着玩。到四轮车那章，你会想自己再过一遍，还是交给他体验？', '我再跑一遍熟悉的那段|让第一次见的人开开看', 't o', 'MOH2010_FOOTAGE MOH2010_PLAY2'),
        ('朋友问你为何记得最后那次救援。你会重开最终章，还是从前几章找它的铺垫？', '重开最终章看清收尾|回头把早先的铺垫接起来', 'q p', 'MOH2010_MAN MOH2010_FOOTAGE'),
    )),
    ('memory', '回想这作具体的地点感和节奏。', (
        ('回想《First In》，先进脑子的是夜里街上那层光，还是 Mother 说话的口气？', '先想起夜色和两边的灯|先想起 Mother 怎么说话', 'a r', 'MOH2010_FOOTAGE MOH2010_PLAY2'),
        ('说到四轮车进山，你记牢的是一段路终于开顺，还是那一路见到的山谷？', '重跑熟了之后的手感|在路上看见的山谷', 'f w', 'MOH2010_PLAY2'),
        ('巴格拉姆的画面还记得多少？你更记得它和夜街的反差，还是和开头接上的剧情？', '开阔跑道和夜街差别很大|两章怎样接成一段故事', 'a s', 'MOH2010_FOOTAGE'),
    )),
    ('people', '回想角色经历和人之间的联系。', (
        ('游戏后来几次切回 Rabbit，你最想看到他自己的变化，还是他和 Mother 怎么相处？', 'Rabbit 一路经历了什么|两个人一路怎样搭着走', 'r o', 'MOH2010_FOOTAGE MOH2010_PLAY2'),
        ('回想 Dusty 那组登场，你先想起两个人怎样互相说话，还是两条故事线终于拼起来？', '队友相处时的感觉|两路最后接上的那一刻', 'o p', 'MOH2010_PLOT MOH2010_PLAY2'),
        ('看到最后 Rabbit 那段，最戳你的是他一路撑过来的样子，还是 Mother 陪着他的反应？', 'Rabbit 自己的那一路|Mother 到最后的反应', 'r s', 'MOH2010_FOOTAGE MOH2010_PLAY2'),
    )),
    ('contrast', '回顾分章、设置和视角变化留下的记忆。', (
        ('重打过第一章以后，新发现多的是画面布置，还是当时没听懂的对话？', '补看了第一遍没顾上的场景|重听才接上人物的话', 'a p', 'MOH2010_FOOTAGE'),
        ('离开巴格拉姆后，你更记得过到检查点的那口气，还是终于能看下一章？', '到检查点终于松一口气|下一章亮起来想接着看', 'f q', 'MOH2010_MAN MOH2010_FOOTAGE'),
        ('回想《Gunfighters》切到空中，你更喜欢镜头下的山谷，还是终于体会到另一组人看见什么？', '喜欢高处望下来的画面|喜欢同一段故事多了视角', 'a r', 'MOH2010_PLOT MOH2010_FOOTAGE'),
    )),
    ('finish', '回想完成进度和音画、人物余味。', (
        ('通关再想起 2010 版，你记得更牢的是开头那批人，还是山间几章的声音？', 'First In 里跟到的那些人|一路换了几次气氛的声音', 'o a', 'MOH2010_FOOTAGE MOH2010_OST'),
        ('最后一章过去后，你最满足的是把战役走到了收尾，还是明白 Rabbit 那条线会成什么样？', '一整段战役走到了结尾|看完 Rabbit 的故事会怎么落下', 'q s', 'MOH2010_FOOTAGE MOH2010_PLAY2'),
        ('说起山谷里的直升机演出，你更在意光和配乐，还是这些角色在话里流露的牵挂？', '空中镜头和配乐的气氛|他们短短几句透露的牵挂', 'a s', 'MOH2010_TRAILER MOH2010_FOOTAGE MOH2010_OST'),
    )),
]


PACKS = [pack(
    'medalofhonor2010pc', '荣誉勋章（2010）', ['steam-47790'],
    'EA Los Angeles 的 2010 年 Windows《荣誉勋章》单人战役。',
    [three_situations(index, key, purpose, *variants)
     for index, (key, purpose, variants) in enumerate(SCENES, 1)],
    notes=('用年份区分同名初代及后来的 Warfighter、Above and Beyond。',
           '以原生 Windows 单人本体为准，不以联网模式或排行榜为前提。'))]
PACKS[0]['sources'] = SOURCES
