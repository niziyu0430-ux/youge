from question_authoring import SIGNALS, pack


PREFIX = 'FA9420'
MANUAL = 'https://ftp.zx.net.nz/pub/Game-Files/SupCom/ForgedAlliance/doc/manual/supcom_manual_us.pdf'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Steam Windows 独立资料片', 'https://store.steampowered.com/app/9420/Supreme_Commander_Forged_Alliance/?l=schinese', 'developer', '钢铁联盟 Windows、繁中界面、单人战役和瑟拉芬。', '排除《最高指挥官》原作及二代。'),
    reference('BUILD', 'Steam public 2845', 'https://steamdb.info/app/9420/depots/', 'store_build_history', 'Steam Windows 正式分支 2845。', '只取 public。'),
    reference('NAME', '繁中 PC 发行标题与中文资料', 'https://acg.gamer.com.tw/acgDetail.php?s=11852', 'firsthand_gameplay', '台湾发行题名《最高指揮官：鋼鐵同盟》，大陆另称钢铁联盟。', '以 Steam App 确认为同一独立资料片。'),
    reference('MANUAL', 'THQ 官方 PC 手册', MANUAL + '#page=2', 'developer', '科技阶、质能和电力、工程机器人、建造邻接与镜头。', '不用光盘安装或历史在线说明。'),
    reference('SETUP', 'THQ 官方 PC 认知与界面', MANUAL + '#page=4', 'developer', '四种阵营 UI、科技阶、战略缩放、指挥机器人能建设。', '仅虚拟操作和显示习惯。'),
    reference('MENU', 'THQ 官方 PC 模式、回放和设置', 'https://ftp.zx.net.nz/pub/Game-Files/SupCom/ForgedAlliance/doc/manual/supcom_manual_uk.pdf#page=5', 'developer', '一个完整战役、CPU 遭遇战、回放、画面与游戏界面。', '不把 GPGnet 视为现行服务。'),
    reference('MONITORS', 'THQ 官方双显示器设置', 'https://taexe.com/uploads/short-url/a1WBVNfaVJu8PePZIuGRj5fdRZi.pdf#page=3', 'developer', '游戏内双显设置。', '只问已经有兼容双显的情况。'),
    reference('VANILLA', 'Steam 玩家区分原版与社区版', 'https://steamcommunity.com/app/9420/discussions/0/611701999517811741/?l=english', 'firsthand_gameplay', '原生单人和 FAF 扩展服务、选图功能区别。', '忽略社区版合作战役和网络服务。'),
    reference('SANDBOX', '原版 PC 遭遇战设置记录', 'https://www.pcgamingwiki.com/wiki/Supreme_Commander%3A_Forged_Alliance', 'firsthand_gameplay', '原版沙盒胜利规则、画面和回放等单机选项。', '仅用已在正式版存在的规则。'),
    reference('ECO', 'Steam 原版质能、邻接、电力实测', 'https://steamcommunity.com/app/9420/discussions/0/405691147591569170/', 'firsthand_gameplay', '电力和质量的连续产耗、储存和邻接。', '只用虚拟资源，不取玩家算出的特定数值。'),
    reference('POWER', 'Steam 原版建筑、工程和储存缓冲实测', 'https://steamcommunity.com/app/9420/discussions/0/1733210552685891971/', 'firsthand_gameplay', '储存和发电、工程机器人协建、消耗和邻接。', '排除武器与漏洞讨论。'),
    reference('TUTORIAL', 'Steam 原版教程和建造玩家记录', 'https://steamcommunity.com/app/9420/discussions/0/2119355556474082505/', 'firsthand_gameplay', '单人教程、工程、矿点和相邻储量。', '不引用玩家提到的 FAF 平衡和战术。'),
    reference('FIRST', 'Steam PC 首关选择阵营实测', 'https://steamcommunity.com/app/9420/discussions/0/5673948479042247949/?l=english', 'firsthand_gameplay', '黑日内才选择战役阵营，继续同一条故事。', '对照官方手册中的单一战役。'),
    reference('CAMPAIGN', 'PC 钢铁联盟六关剧情录屏', 'https://www.youtube.com/watch?v=72Dkb5ocWOw', 'firsthand_gameplay', '黑日、黎明、红旗、熔毁、心灵游戏、霸主及队友对白。', '只用角色、过场和任务名称。'),
    reference('LAUNCHPLAY', '初发 PC 版本实玩和界面', 'https://as.com/meristation/2007/11/21/analisis/1195628580_018170.html', 'firsthand_gameplay', '六关、三人类阵营选择、科技层、紧凑界面、Jeremy Soule 音乐。', '不用旧联网和战斗描述。'),
    reference('DAWN', '原版 PC 黎明关的 Rhiza 与简报', 'https://www.youtube.com/watch?v=82O1fgUrQtE', 'firsthand_gameplay', '黎明关的剧情、Rhiza 的出现与任务画面变化。', '只问人物、地图和演出。'),
]


SLOTS = [
    ('第一次怎么进这部资料片', '以独立战役、原生教程、遭遇战自定义构成不同起点。', [
        ('第一次开《钢铁联盟》。你先从“黑日”进入联盟故事，还是开教程试一遍工程机器人的建造栏？', 'MENU TUTORIAL CAMPAIGN',
         [('开黑日，想先看看这几股人为什么会联手', 's'), ('开教程，先弄懂面板上两种资源和建造栏', 'p')]),
        ('想单独看看瑟拉芬。你在单人遭遇战选他们，还是回战役看联盟第一次遇见他们的场景？', 'STEAM MENU SANDBOX CAMPAIGN',
         [('选瑟拉芬，想点开他们自己的界面看看', 'i'), ('回战役，想知道初次见面的情形', 's')]),
        ('单人遭遇战新建房间时，你用沙盒规则一个人修基地，还是保留电脑席位玩一局完整对局？', 'MENU SANDBOX VANILLA',
         [('开沙盒，想慢慢看看几种建筑怎么连', 'g'), ('加电脑，想从头到结算走一趟', 'r')]),
    ]),
    ('黑日首关的名单怎么选', '用首关阵营、已选阵营的界面和独立重档的不同决定。', [
        ('“黑日”开场让你选阵营。你选联合地球联邦 UEF，还是选外观和界面都不同的 Cybran？', 'FIRST CAMPAIGN LAUNCHPLAY',
         [('选 UEF，想先从自己眼熟的这方看', 't'), ('选 Cybran，想试试以前没用过的界面', 'i')]),
        ('战役里已经选了 Aeon。你保留它的面板样式，还是试试把界面切成另一个阵营的样式？', 'SETUP FIRST',
         [('留 Aeon，画面和故事是同一个阵营比较有感觉', 's'), ('换界面，想找一套看资源更顺眼的样式', 'p')]),
        ('已经用 UEF 走过一遍六关。你想另开 Aeon 看它自己的简报，还是重玩 UEF 那个还没摸熟的章节？', 'FIRST CAMPAIGN LAUNCHPLAY',
         [('开 Aeon，熟关卡遇到不同的人会更有意思', 'w'), ('重玩 UEF，想把那一关完整玩顺', 'c')]),
    ]),
    ('质量和电力这次先补哪个', '以游戏流量计、储量和两类建造资源做虚拟经营取舍。', [
        ('质量还够，电力表一直见底。你先让一项工程停一会儿，还是先安排新发电建筑？', 'ECO POWER MANUAL',
         [('停一项，想先看看哪些工程真在用电', 'p'), ('先发电，不想等每次开工才发现又缺', 'g')]),
        ('电力总是满，质量又不够用。你先添一台耗电换质量的设施，还是让工程机器人去接新矿点？', 'ECO TUTORIAL MANUAL',
         [('添转换设施，正好用掉多出来的电力', 'q'), ('接新矿点，想试试把基地做到了另一片地', 'w')]),
        ('基地准备做一项工程，接下来电力会有一阵高消耗。你先添储存缓冲，还是先提高发电量？', 'ECO POWER',
         [('添储存，这波用完就能回到原来的节奏', 'y'), ('加发电，后面几项工程也想一起做', 'g')]),
    ]),
    ('工程机器人这一趟负责什么', '通过独立建设、协建与回收面板，问三种真实优先级。', [
        ('两台工程机器人都空了。你让一台帮另一台把车间建完，还是把它们分去两个待建点？', 'POWER MANUAL SETUP',
         [('先合建一个，最想看到那栋先能用起来', 'f'), ('分开工作，两处安排我都想开始做', 'r')]),
        ('工厂刚升到二阶，你先让它造一台二阶工程机器人，还是让现有的一阶工程机器人把手头工程收完？', 'SETUP POWER',
         [('先造二阶，想早点看看新建造栏有什么', 'i'), ('先收旧工程，手头这组已经建一半了', 'c')]),
        ('沙盒里工程位不够用。你先给工程机器人排一串小设施，还是让它把零散的废料回收到账？', 'MANUAL SANDBOX TUTORIAL',
         [('排设施，想趁布局还记得赶快摆下去', 'b'), ('做回收，质量表空了好一阵了', 'q')]),
    ]),
    ('基地那几格怎么摆', '围绕游戏专用的邻接奖励、视觉布局和虚构建设。', [
        ('新发电站能贴工厂，也能单独放在空地。你追求相邻的耗电优惠，还是给这片工厂多留点空位？', 'ECO POWER MANUAL',
         [('贴工厂，想看看面板上的消耗能降多少', 'q'), ('放空地，想给下一批建筑留足位置', 'b')]),
        ('矿机周围能放质量仓加产出，也能先腾地方做别的。你把格子填上，还是先留白？', 'TUTORIAL ECO MANUAL',
         [('摆质量仓，矿机旁边的加成我想先试', 'g'), ('留白，接下来会建什么还没定下来', 'i')]),
        ('沙盒里有两个可用工地。你把质能和电力建筑集中在一处，还是分成两片，各自修成一小块？', 'SANDBOX MANUAL ECO',
         [('集中一处，想在同一个镜头里看生产线', 'q'), ('分成两片，想从不同角度看各自的布局', 'b')]),
    ]),
    ('界面这一格看多远', '区分缩放、双屏和面板显示的两两选择。', [
        ('战略缩放一下拉开，建筑变成图标。你留在全图看几处工地，还是拉回去看眼前这栋的进度？', 'SETUP MANUAL LAUNCHPLAY',
         [('看全图，想把分散的项目一起过一遍', 'g'), ('看近处，想看着正在修的建筑完工', 'f')]),
        ('用双显示器玩时，你留副屏一直看全图，还是继续在一块屏幕上随时拉近拉远？', 'MONITORS SETUP',
         [('副屏常驻全图，想让一个视图一直在那儿', 'r'), ('在一屏缩放，想先把眼前的信息看清楚', 'f')]),
        ('重玩“红旗”时镜头拉到全图，旁边还开着任务目标栏。你先读新目标，还是看刚展开的地图部分？', 'SETUP MANUAL CAMPAIGN',
         [('先读目标，想确认上一段接到这里该做什么', 'q'), ('先看新地图，想知道这次地图变大了多少', 'w')]),
    ]),
    ('技术升到下一阶之后', '以三阶工厂、资源耗用和独立虚构指挥机器人升级作答。', [
        ('一阶工厂手头还能继续做工程机器人。这一局你先把厂升二阶，还是让一阶再多做几台？', 'SETUP MANUAL POWER',
         [('先升二阶，想把新的建筑类别早点开出来', 'i'), ('先做几台，基地眼下有好几处要建', 'g')]),
        ('指挥机器人的升级面板能开更高阶建造。你先给它升级，还是把高级建造留给工厂出来的工程机器人？', 'SETUP MANUAL POWER',
         [('升指挥机，平时用它点建筑比较顺手', 't'), ('让工程机器人负责，想把各自要做的事分开', 'r')]),
        ('沙盒里已经开到三阶。你继续往实验级建造栏看看，还是回头把三阶发电和质量产出跑顺？', 'SETUP SANDBOX ECO',
         [('看实验级，先看看菜单还能开出什么', 'w'), ('先管产出，想让现在的基地运转得更顺', 'q')]),
    ]),
    ('停下来前再看什么', '以原生回放、未完成章节与经济面板验证为不同停顿点。', [
        ('一局单人遭遇战刚结束。你保存回放看哪段开始缺电，还是用相同条件再开一局试新的生产安排？', 'MENU ECO SANDBOX',
         [('存回放，想先把那次短缺的过程看明白', 'p'), ('再开一局，想现在就试试手头的改法', 'f')]),
        ('打完“黎明”以后，你先听完 Rhiza 的简报，再接“红旗”；还是把进度先留在菜单？', 'DAWN CAMPAIGN MENU',
         [('继续听，想把角色和剧情连起来', 's'), ('先留进度，想下次有空再完整开一关', 'y')]),
        ('虚构基地的质量表明明快满了，几座设施还没开始。你先翻每秒收支，还是逐个看工程机器人队列？', 'POWER ECO MANUAL',
         [('看收支，想先排除还有一项资源不够', 'q'), ('看队列，想确认每个工程机器人有没有排到活', 'r')]),
    ]),
    ('联盟这段故事哪一幕记得住', '回顾 Rhiza、Fletcher 和其他联盟角色在剧情的节点。', [
        ('钢铁联盟打到“黎明”，你更记得 Rhiza 第一次出现在画面，还是那一关的星球背景？', 'DAWN CAMPAIGN',
         [('记得 Rhiza，后来很快就认得她是哪一方的人', 'o'), ('记得地图，那一关和黑日的画面差很多', 'w')]),
        ('回想“心灵游戏”那几段，你更记得 Fletcher 的说话方式，还是从简报里看见 QAI 的名字再次出现？', 'CAMPAIGN LAUNCHPLAY',
         [('记得 Fletcher，后来我一直留意他怎么说', 'o'), ('记得 QAI，想知道它和其他人有什么联系', 'p')]),
        ('看完最后的“霸主”，你想重看角色在最后一关怎么说，还是从六关菜单回找第一场“黑日”？', 'CAMPAIGN LAUNCHPLAY MENU',
         [('重看角色，看看最后大家怎样收场', 's'), ('回黑日，想对照开头时联盟还是什么样子', 'c')]),
    ]),
    ('哪一刻让基地终于转起来', '回看游戏内流量、科技阶和多工程选项的不同里程碑。', [
        ('想起建起来的第一座基地，记得更清的是质量和电力都转成正数，还是工程机器人把一串设施接起来？', 'ECO POWER MANUAL',
         [('记得收支，终于不用每开一个工程就停一次', 'q'), ('记得工程，几处一起动了才像自己的基地', 'b')]),
        ('第一次看到二阶建造页，你更想记住多出来的建筑，还是自己舍得停下一批一阶生产的那一刻？', 'SETUP POWER',
         [('记住新建筑，点开那排东西时特别新鲜', 'i'), ('记住停产转阶，那一下感觉终于做了决定', 'r')]),
        ('试过给矿机加质量仓、再另造新矿机后，更想回看旧矿旁小小的布局，还是大图上后来多出的两三个矿点？', 'TUTORIAL ECO SETUP',
         [('看原来的小布局，那几格我挪过几个版本', 'b'), ('看新矿点，想看看基地后来铺到哪儿', 'g')]),
    ]),
    ('画面留下哪种印象', '从编排方式、界面主题和音乐回顾独立资料片体验。', [
        ('第一次把画面从工程机器人拉到整张图，你更记得它缩成图标，还是地图一次铺满了屏幕？', 'SETUP LAUNCHPLAY',
         [('记得图标，它再小我也知道该找谁', 'o'), ('记得大地图，一眼看到了之前没注意的地方', 'w')]),
        ('在几种阵营面板里切过样式后，你还能认出常用阵营的颜色，还是只记得哪套表最容易扫到数字？', 'SETUP LAUNCHPLAY',
         [('记得颜色，那套面板一出现就像回到那一阵营', 's'), ('记得数字，面板一开能很快看出现在缺什么', 'p')]),
        ('想起《钢铁联盟》的老档，是背景配乐先在脑子里响起来，还是小小的机体在全地图镜头下的样子？', 'LAUNCHPLAY CAMPAIGN',
         [('先想起配乐，听见就能想起那一整段', 's'), ('先想起画面，拉得越远越能感觉它的规模', 'w')]),
    ]),
    ('哪一局还值得重开', '通过沙盒、看回放和角色路线留下三种收尾。', [
        ('沙盒试过几个建筑方案之后，你想留最整齐的一版，还是重开一张地图从没摆过的地形试？', 'SANDBOX MENU SETUP',
         [('留现有那版，难得把几套设施摆顺了', 'b'), ('重开一张，看到新地形会有更多想试的东西', 'i')]),
        ('看过单人遭遇战回放时，你更愿意停在第一座工厂完工，还是最后一次把地图画面拉到全图？', 'MENU SETUP',
         [('看工厂完工，还记得建它前手头只有什么', 'g'), ('看全图，想回想最后东西都摆到了哪里', 'w')]),
        ('重玩“黑日”后发现熟关能换阵营。你更想看 Cybran 的后续对白，还是在原阵营里调整一个从没用过的界面设置？', 'FIRST SETUP CAMPAIGN',
         [('看 Cybran，对比同一段里角色说法的变化', 's'), ('留原阵营，试试另一套功能怎么用得顺', 'p')]),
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
            'interpretation_boundary': '按 Steam Windows《最高指挥官：钢铁联盟》独立资料片的原生体验作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.supreme-commander-forged-alliance', '最高指挥官：钢铁联盟', ['steam-9420'],
    'Steam Windows 独立资料片（public 2845）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 9420 正式单人。繁中上市名《最高指揮官：鋼鐵同盟》，大陆常见别名钢铁联盟。',
           '采用六个单人任务、单人遭遇战和沙盒、原生镜头、机器人与虚构资源系统。',
           '不混原作 Steam App 9350、二代或 Forged Alliance Forever 社区版。'),
)]
