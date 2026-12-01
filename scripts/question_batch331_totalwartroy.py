from question_authoring import SIGNALS, pack


PREFIX = 'TROY1099410'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'SEGA Steam 简中本体商品', 'https://store.steampowered.com/app/1099410/A_Total_War_Saga_TROY/?l=schinese', 'developer', '官方中文名、Windows、2021 年 Steam 正式发行与《伊利亚特》背景。', '不是《法老 王朝版》的同名阵营。'),
    reference('BUILD', 'Windows public 17040201', 'https://steamdb.info/app/1099410/depots/', 'store_build_history', '当前正式 Windows 构建与简中语言包。', '排除 Mac、预览与模组。'),
    reference('FAQ', 'SEGA 本体玩法与版本总览', 'https://support.sega.com/hc/en-us/articles/41442403668113-A-TOTAL-WAR-SAGA-TROY-FAQ', 'developer', '八位英雄、五资源、城镇、爱琴海地图和神意。', '关注战役菜单和故事。'),
    reference('MODES', 'SEGA 同期免费更新说明', 'https://support.sega.com/hc/en-gb/articles/4404774674321-A-TOTAL-WAR-SAGA-TROY-MYTHOS-FAQ', 'developer', '本体历史模式和原有的神话背后真实模式，行政负担、影响力和皇家法令。', '无 Mythos 专属内容。'),
    reference('TRADE', 'Total War 官方交易实机', 'https://www.youtube.com/watch?v=y1AYlyTSYUM', 'developer', '单次和按回合易货、收支、报价和可靠度。', '仅限游戏内交易选项。'),
    reference('ECON', 'Total War 官方五资源实机', 'https://www.youtube.com/watch?v=6VQdVYQoT0g', 'developer', '粮食、木、石、青铜、金，以及资源产地和用途。', '只采用实际游戏界面。'),
    reference('CULT', 'Total War 官方神祇与崇拜实机', 'https://www.youtube.com/watch?v=8CvkRywDTxc', 'developer', '神意面板、青睐、奉献、改奉神祇、祷告。', '只用本体《神话背后的真实》里的面板。'),
    reference('CA', 'Creative Assembly 设计师亲述', 'https://www.redbull.com/gb-en/a-total-war-saga-troy-tips-guide', 'developer', '首发英雄、赫克托耳与帕里斯继承进度、神祇与选择性发展。', '只引用角色经营与界面。'),
    reference('BUILDING', 'PC 实玩｜城镇资源与皇家法令', 'https://www.pcinvasion.com/TOTAL-WAR-SAGA-TROY-BEGINNERS-GUIDE/', 'firsthand_gameplay', '资源地标识、皇家法令、史诗任务、神意和集结事件选项。', '不采用首发漏洞、战术或已经更新的费用。'),
    reference('PARIS', 'Windows 实玩｜帕里斯、海伦与继承', 'https://www.pcgamesn.com/total-war-saga-troy/paris-guide-start-position-campaign-mechanics-unique-units', 'firsthand_gameplay', '海伦宴会、祈祷集会、重聚、心情和普里阿摩斯继承进度。', '不用具体数值、军事结论或付费角色。'),
    reference('SARP', 'Windows 实玩｜萨尔佩冬的利西亚贸易', 'https://www.pcgamesn.com/total-war-saga-troy/sarpedon-guide-start-position-campaign-mechanics-unique-units', 'firsthand_gameplay', '白花岗岩、米诺斯遗物、资源分配及可请求珍宝的贸易任务。', '只用建筑与仪式取舍。'),
    reference('HECTOR', 'Steam 本体实玩｜赫克托耳的阿苏瓦联盟', 'https://www.youtube.com/watch?v=FW1IImEgA0s&t=32s', 'firsthand_gameplay', '领袖面板、阿苏瓦联盟、继承和城市特色。', '仅选游戏内联盟、故事和经济信息。'),
    reference('EPIC', 'Steam 正式本体成就和实玩记录', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2602635284', 'firsthand_gameplay', '赫克托耳联盟、两兄弟继承、分派系的荷马胜利目标。', '过滤包内付费成就及军事做法。'),
    reference('MAP', 'Total War 官方爱琴海战役地图', 'https://www.youtube.com/watch?v=mcYNhzwKz00', 'developer', '奥林波斯、利姆诺斯、爱琴海的城镇和区域美术。', '用来识别可见地形与画面。'),
    reference('PHOTO', '官方摄影模式实机说明', 'https://www.youtube.com/watch?v=favEMYkyLp0', 'developer', '摄影模式的场景、镜头、滤镜。', '只提观察和截图。'),
    reference('FREE', 'Feral 发行公告｜免费阿尔忒弥斯和摄影', 'https://www.feralinteractive.com/en/news/the-hunt-is-on-artemis-arrives-amid-blood-glory-in-a-total-war-saga-troy/', 'developer', '与资料片同批免费加入的阿尔忒弥斯与拍照模式。', '同时与 Windows 官方摄影实机核对，排除扩展画面。'),
    reference('ACH', 'Total War 官方阿喀琉斯人物和配音', 'https://www.youtube.com/watch?v=cyxoWw4ZfS4', 'developer', '阿喀琉斯角色呈现和本体身份。', '只引用人物叙事。'),
]


SLOTS = [
    ('打开战役选哪边', '三种不同的游戏内模式和人物入口。', [
        ('新开一档时，你选《神话背后的真实》，还是选免费更新加的历史模式？', 'STEAM BUILD MODES FAQ',
         [('选前者，想看荷马故事在地图上变成什么', 's'), ('选历史模式，想体验这一版的青铜时代日常', 'p')]),
        ('领袖页上有赫克托耳，也有阿喀琉斯。你想跟哪一位进入爱琴海？', 'FAQ CA ACH HECTOR',
         [('选赫克托耳，想看看特洛伊王子怎么成事', 's'), ('选阿喀琉斯，喜欢他很鲜明的人物脾气', 'r')]),
        ('要换一个新角色，你选要经营利西亚贸易的萨尔佩冬，还是选要常与海伦相聚的帕里斯？', 'CA SARP PARIS FAQ',
         [('选萨尔佩冬，想试这次靠交换物资行不行', 'b'), ('选帕里斯，想看看海伦让整趟故事怎样变', 'o')]),
    ]),
    ('帕里斯和赫克托耳各顾哪头', '以实装的海伦访问和国王青睐做非作战取舍。', [
        ('海伦已经和帕里斯分开几回合。你让海伦赴一场新城宴会，还是让帕里斯回她所在的城？', 'PARIS CA',
         [('办宴会，顺便让那座城沾点她的影响', 'b'), ('帕里斯回城，这一趟只想先让两人见面', 'o')]),
        ('帕里斯的城里能办宴会，也能办祈祷集会。海伦这次去哪里？', 'PARIS CULT',
         [('办宴会，想让这座城的人口长快一点', 'g'), ('办祈祷集会，想让这次祭司仪式更有收获', 'b')]),
        ('普里阿摩斯的任务页可继续加青睐，阿苏瓦联盟也有新消息。赫克托耳这回合先看哪边？', 'CA HECTOR EPIC',
         [('看继承任务，我想把这一阶奖励做出来', 'q'), ('看联盟，想知道盟友这阵子有什么变化', 'o')]),
    ]),
    ('神意面板这一笔怎么用', '比较祭礼、祷告或改奉等本体菜单。', [
        ('神意面板上阿波罗还差一点升阶。你花粮食办祭礼，还是留粮食做眼前的事？', 'CULT FAQ',
         [('办祭礼，差的那一阶想现在补齐', 'q'), ('先留粮，城里的下一笔开支已经排好', 'y')]),
        ('一座城已有神庙。你给当前祭祀的神祷告，还是改奉另一位，试试新加成？', 'CULT FAQ FREE',
         [('祷告，想让原先那套加成继续发挥', 'g'), ('改奉，想看看另一位神怎么影响这座城', 'i')]),
        ('神意面板上已有一位神青睐很高，也可以把资源分给第二位。你想继续加一尊，还是多试一尊？', 'CULT FAQ',
         [('继续把原来的维持住，想弄懂一条线先', 't'), ('开第二条，有两种祝福可以搭一搭', 'b')]),
    ]),
    ('这笔易货现在换还是慢慢换', '用真实报价类型和游戏资源收支问取舍。', [
        ('城里差木材，友方能一次补足，也能连几回合送。你选哪种易货？', 'TRADE ECON FAQ',
         [('一次换齐，现成一栋建筑就等这批木头', 'f'), ('按回合换，让后几笔木材也有着落', 'g')]),
        ('对方想要青铜或黄金，两个报价都能换足石料。你更愿意交哪一种？', 'TRADE ECON',
         [('交青铜，黄金还可以留着谈更难的货', 'y'), ('交黄金，手里的青铜另有一项已排的用途', 'q')]),
        ('两份换粮报价都够用。一家给的量多，另一家和你一直有往来，你选谁？', 'TRADE ECON',
         [('选量多的，到了手就能做想做的事情', 'f'), ('选熟伙伴，几回合的来往更踏实', 'o')]),
    ]),
    ('这座城的资源花到哪', '用产地标记、建设资源和皇家法令做真实经济取舍。', [
        ('木材产地还能加生产建筑，省会也正等升级。手里的木头先放在哪里？', 'ECON BUILDING FAQ',
         [('放木材产地，我想以后多一份稳定收入', 'g'), ('先升省会，这项工程已经等了几回合', 'q')]),
        ('皇家法令页已经能选一项民生加成。你优先让行省更开心，还是拉高派系影响力？', 'BUILDING MODES FAQ',
         [('先选幸福度，城里的怨气想缓一缓', 'o'), ('选影响力，想让这一片发展更顺', 'g')]),
        ('两处聚落的资源牌，一个是木，一个是石。下一笔建筑资源先投手上更少的，还是投现成的主产地？', 'ECON BUILDING TRADE',
         [('补缺的，想少依赖一直交换那一项', 'y'), ('投主产地，打算再用它换别处的物资', 'b')]),
    ]),
    ('利西亚的珍宝怎么用', '利用萨尔佩冬特有贸易、白花岗岩和米诺斯遗物。', [
        ('萨尔佩冬的白花岗岩够分配了。你现在用来省主建筑工期，还是等下一个建设高峰？', 'SARP CA',
         [('现在用，这批主建筑想早些亮起来', 'f'), ('先存着，等需要一起开工的城再用', 'y')]),
        ('利西亚贸易页有两家能送珍宝。你请求白花岗岩，还是要米诺斯遗物？', 'SARP CA CULT',
         [('要白花岗岩，先给城建省些工期', 'q'), ('要米诺斯遗物，想让仪式与影响力接上', 'b')]),
        ('一位伙伴能做普通易货，也能谈利西亚贸易。你先补短缺的木头，还是先打开珍宝请求？', 'SARP TRADE ECON',
         [('先换木头，这一回合的建筑就在等它', 'q'), ('先看珍宝，想把这个角色特有的路用起来', 'i')]),
    ]),
    ('任务和剧情选项先点哪项', '用原版史诗任务、集结事件和技能栏作真实入口。', [
        ('史诗任务刚更新，城市也有工程等着排。你先看这一章的任务，还是先把工程确定下来？', 'BUILDING EPIC FAQ',
         [('先读史诗任务，想知道荷马线接下来讲谁', 's'), ('先排城建，怕漏了早就打算盖的那栋', 'q')]),
        ('战役弹出《集结大军》的阵营表态。你回应自己一方，还是选择以后再决定？', 'BUILDING CA FAQ',
         [('现在表态，想让这段故事的立场更清楚', 'o'), ('暂缓，想先看地图上各家都怎么选', 'p')]),
        ('女祭司升了一级，能加仪式青睐，也能先留着点数。你现在点，还是等看到下一阶？', 'BUILDING CULT',
         [('现在加，让眼下常办的仪式更顺一点', 't'), ('先留点，看看下一阶能不能接上整个搭配', 'y')]),
    ]),
    ('这一回合最先打开哪里', '用游戏内战役界面、城市收支和摄影实装选择。', [
        ('大地图点开一座城，既能翻资源收支，也能把镜头拉近看它的样子。你先做哪件？', 'MAP FAQ ECON',
         [('先看收支，想知道这座城市能提供什么', 'p'), ('先拉近，在地图上认认这地方长什么样', 'w')]),
        ('你在回放里看到爱琴海岸的风景。开摄影模式后，你先找镜头，还是先试滤镜？', 'MAP PHOTO FREE',
         [('先定镜头，找一个看得见海和城的位置', 'b'), ('先试滤镜，看看能不能做成陶绘的色调', 'i')]),
        ('战役的影响力在数个行省变化。你先点皇家法令查看还能加什么，还是看某个城镇的详细产出？', 'BUILDING MODES ECON',
         [('看皇家法令，想弄清整个派系有哪项能改', 'p'), ('看城镇，先把影响最明显的那一处弄懂', 't')]),
    ]),
    ('哪段人物经历更清楚', '让角色表情、海伦事件和两兄弟的继承形成不同回忆。', [
        ('回想帕里斯这档，你更记得海伦来赴宴，还是普里阿摩斯那页达到一阶新青睐？', 'PARIS CA',
         [('记得海伦赴宴，城里和人物同时有反应', 'o'), ('记得继承进度，一项一项做满才到了这步', 'q')]),
        ('想起赫克托耳，你更记得地图上的阿苏瓦盟友，还是和帕里斯一直并排显示的继承进度？', 'HECTOR EPIC CA',
         [('记得盟友，地图上的许多城后来都有来往', 'o'), ('记得两兄弟，那条进度让我一直知道自己玩的是谁', 's')]),
        ('打过阿喀琉斯后，你更记得他刚出场的立绘与声音，还是自己的史诗任务慢慢铺开的过程？', 'ACH FAQ BUILDING',
         [('记得角色出场，第一次听到声音就认出他', 's'), ('记得做任务，那些条目让我愿意接着玩', 'q')]),
    ]),
    ('买到的东西怎么留下印象', '回顾专属珍宝、城市资源和正式易货体验。', [
        ('第一次稳定做成按回合易货，你更记得木头准时补进来，还是以后敢早些排建筑了？', 'TRADE ECON',
         [('记得按回合到账，先前的担心慢慢放下了', 'y'), ('记得能排建筑，那笔交易让一整片城都活过来', 'b')]),
        ('利西亚开档后，你印象深的是第一批白花岗岩进账，还是它真的让几个主建筑做得更快？', 'SARP CA',
         [('记得进账，第一次看到三种珍宝里有了库存', 'c'), ('记得工期变短，资源用上才看到差别', 'b')]),
        ('回想一座资源城养起来的时候，你更记得地图上的资源牌，还是打开账户看到产量上涨？', 'ECON BUILDING MAP',
         [('记得资源牌，一眼就认得那座城是做什么的', 'c'), ('记得产量上涨，投资终于明显回来', 'g')]),
    ]),
    ('神意给这一局留下什么', '回看祷告、崇拜等级和神庙位置的具体经历。', [
        ('第一次将一位神的青睐攒到高阶，你更记得神意页的徽记，还是花了好几回合才攒齐？', 'CULT FAQ',
         [('记得徽记，终于点亮一直惦记的那一格', 'c'), ('记得攒的过程，每一笔资源都还记得', 'g')]),
        ('玩过祭礼和祷告后，你更容易记起一下涨起来的青睐，还是祷告给行省带来的短期变化？', 'CULT BUILDING',
         [('记得青睐跳了一截，当时刚好需要那个进度', 'q'), ('记得祷告实际改变哪里，想看它是怎么起效的', 'p')]),
        ('回看亲手修过的神庙，你更记得它在城图上的模样，还是改奉另一位神后面板的变化？', 'CULT MAP',
         [('记得城里的样子，拉近镜头时总会去看', 'i'), ('记得改奉，我那时才看懂选择会改哪些东西', 'p')]),
    ]),
    ('下一次仍想回到哪一幕', '回顾本体胜利界面、海岸与摄影的不同乐趣。', [
        ('战役后期，你最记得荷马目标把角色带到故事结尾，还是标准胜利那张更长的进度清单？', 'EPIC FAQ BUILDING',
         [('记得荷马目标，那个角色最后总算有了交代', 's'), ('记得进度清单，那一路一直知道下一步干什么', 'q')]),
        ('想起战役大地图，你先想到爱琴海岸上的一座港城，还是镜头扫到奥林波斯的远景？', 'MAP FAQ',
         [('想起港城，它和我玩过的这一局绑在一起', 'r'), ('想起远景，第一眼就想知道更远的地方', 'w')]),
        ('回看摄影模式存下的画面，你更想留一张认得出游戏场景的，还是留自己调出最喜欢色调的那张？', 'PHOTO FREE MAP',
         [('留能认出场景的，记得当时为什么停在那里', 'c'), ('留色调最合心的，那天试了好几次才定下来', 'i')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《全面战争传奇：特洛伊》本体战役作答。涉及神意时用本体《神话背后的真实》模式。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.total-war-saga-troy', '全面战争传奇：特洛伊', ['steam-1099410'],
    'Steam Windows 正式本体（public 17040201）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 1099410，2025-01-17 Windows 正式构建 17040201，使用 Steam 官方简中商品名。',
           '范围为本体首发八位英雄、免费历史模式、原有神话背后的真实模式及对应战役系统。',
           '不使用 Mythos、亚马逊、埃阿斯与狄俄墨得斯、瑞索斯与门农以及《法老 王朝版》的专属内容。'),
)]
