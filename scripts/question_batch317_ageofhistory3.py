from question_authoring import SIGNALS, pack


PREFIX = 'AH32772750'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', '官方 Steam 简中商品', 'https://store.steampowered.com/app/2772750/?l=schinese', 'developer', '历史时代3、PC、剧本、科技、文明及工坊。', '本题包以本体单人为准。'),
    reference('BUILD', 'Windows public 25930842', 'https://steamdb.info/app/2772750/depots/', 'store_build_history', '2026-10-14 Windows 正式公开版。', '排除联机与测试分支。'),
    reference('SCENE', 'Łukasz 本体剧本年代名单', 'https://steamcommunity.com/app/2772750/eventcomments/6641211904328140878/', 'developer', '古代世界、476、1440、1836、近现代剧本。', '只用本体标准地图可选剧本。'),
    reference('LIST', '开发者核对正式地球剧本索引', 'https://steamcommunity.com/app/2772750/discussions/3/4694532668678745903/', 'developer', '195 汉末、1066、1440、1836 与 550 BC 索引。', '仅用于年代，不引用修复操作。'),
    reference('UPDATE', '官方 2026 年剧本编辑和混沌时代更新', 'https://steamcommunity.com/app/2772750/allnews/', 'developer', '文明模板、开局新增文明、仅中立省份、混沌时代和旗帜编辑。', '用 Windows 已发布版本，回避测试预告。'),
    reference('ECO', 'Łukasz 资源和省份经济开发日志', 'https://store.steampowered.com/news/posts/?enddate=1713133679&feed=steam_community_announcements', 'developer', '各省资源、经济投资、产出与科技解锁特产建筑。', '效果按公开版，不引用旧数值。'),
    reference('TECH', 'Łukasz 科技树与文明特长日志', 'https://store.steampowered.com/news/posts/?enddate=1714679389&feed=steam_community_announcements', 'developer', '研究顾问、科技树、科技建筑、文明优势点。', '只讨论经济与科研。'),
    reference('CAP', 'Łukasz 首都升级开发日志', 'https://store.steampowered.com/news/posts/?enddate=1713318071&feed=steam_community_announcements', 'developer', '金币升级首都、文明特长与财政。', '用本体已落地界面与定性效果。'),
    reference('LEGACY', 'Łukasz 文明传承说明', 'https://store.steampowered.com/news/app/2772750/view/7792991106427370536', 'developer', '传承点数、解锁传承与省份投资。', '只问游戏抽象点数。'),
    reference('GOV', 'Łukasz 游戏政体数据说明', 'https://steamcommunity.com/app/2772750/discussions/4/4632608644979033537/?l=dutch', 'developer', '政体有科技要求和界面差异，君主制例子。', '不写现实治理建议。'),
    reference('BUILDING', 'Łukasz 经济设施规格与效果', 'https://steamcommunity.com/app/2772750/discussions/4/4632608644979033333/', 'developer', '本体机械化农场、科研点数、当地增长、建设费用。', '只引用正式游戏的菜单项目。'),
    reference('EVENT', 'Łukasz 自订场景事件条件说明', 'https://steamcommunity.com/app/2772750/discussions/4/4694532371788117283/', 'developer', '人口、产出、时间、科技和建设目标的可选条件。', '不问脚本写法，模拟经营。'),
    reference('BUDGET', 'PC 预算明细实玩报告', 'https://www.reddit.com/r/AgeOfCivilizations/comments/1htlxai/', 'firsthand_gameplay', '预算视图点展开支和各省收入。', '仅以可玩的界面为证。'),
    reference('RESOURCE', 'PC 省份资源与排名实玩', 'https://www.reddit.com/r/AgeOfCivilizations/comments/1kjm207/', 'firsthand_gameplay', '省份资源图标、产出列表、排名和省份升级。', '不采用用户推算的固定数值。'),
    reference('RULER', 'PC 政体图标实玩', 'https://www.reddit.com/r/AgeOfCivilizations/comments/1gh2hl7/', 'firsthand_gameplay', '面板从当前政体图标选择可用政体。', '仅改变游戏模拟状态。'),
    reference('WORKSHOP', 'Age of History 3 正式 Steam 工坊', 'https://steamcommunity.com/app/2772750/workshop/', 'developer', '本体编辑作品按场景、旗帜、事件和地图分类。', '不依赖任何特定模组。'),
]


SLOTS = [
    ('用哪张年代地图起档', '用确实能选的时间点辨别地图探索和熟悉程度。', [
        ('本体选页上有 195 年汉末和 1440 年。你先开哪个档？', 'LIST SCENE STEAM',
         [('开汉末，想从熟悉的地点认一认地图', 'h'), ('开 1440，想看看另一套文明名单', 'w')]),
        ('公元前 550 年和 476 年的地图都没看过。你先看古代世界，还是看永恒之城刚落幕的剧本？', 'LIST SCENE',
         [('看古代，想认认地图上更陌生的文明', 'w'), ('看 476 年，想从有故事的那个节点开始', 's')]),
        ('同一片地区在 1440 年和 1836 年都能选。你先开旧一点的，还是先挑科技较多的晚剧本？', 'SCENE LIST TECH',
         [('开旧剧本，想从早期一路自己养起来', 'g'), ('开晚剧本，想先看看后期有哪些建设可选', 'i')]),
    ]),
    ('金币在省份先花哪', '用省份栏资源、投资、建设选择区分玩家偏好。', [
        ('一省能做特产设施，另一个省已有不错的经济。你先建特产，还是给旧产业追加投资？', 'ECO BUILDING RESOURCE',
         [('先做特产，想把新的一种货做起来', 'i'), ('投现有产业，想让原来这条收入更稳', 'y')]),
        ('省份栏里，基础设施和税收效率项目都能办。你先安排哪项？', 'ECO BUILDING LEGACY EVENT',
         [('做基础设施，给当地后面的建设留余地', 'y'), ('做税收项目，想看本月进账能不能快些变好', 'f')]),
        ('预算表的生产栏目刚涨。你点击看是哪一省变了，还是先开资源榜看哪些货的名次升了？', 'BUDGET RESOURCE ECO',
         [('看各省，想把报表上的变化和地图对起来', 'p'), ('看资源榜，想知道这局哪种货最出挑', 'k')]),
    ]),
    ('科技树下一项选什么', '比较研究速度、民生建筑解锁和科研长期投入。', [
        ('科技树上有能开本地特产建筑的路线，也有能提科研的路线。你先选哪一边？', 'TECH ECO BUILDING',
         [('开特产，想让已看中的那省马上有事做', 'q'), ('提科研，想让后面几项也早点排上', 'g')]),
        ('金币够请一位创新顾问，也能分给刚开放的省份设施。先请人，还是先把地方建起来？', 'TECH BUILDING ECO',
         [('先请顾问，想让研究这一块持续往前走', 'g'), ('先建省份，想试试新设施这次有没有用', 'f')]),
        ('机械化农场还没解锁。你先从设施说明反查科技，还是按原进度研究，等它用得上再看？', 'BUILDING TECH',
         [('反查，喜欢先弄清这座建筑到底缺哪个条件', 'p'), ('按原进度，我手头这项弄完再说', 'q')]),
    ]),
    ('首都和传承哪个先养', '从城市投资与点数菜单观察成长和分配习惯。', [
        ('钱只够先升首都，或者先让几个普通省份开工。你这次投给哪里？', 'CAP ECO BUILDING',
         [('先升首都，想接着打开下一层城市能力', 'g'), ('分给几个省，想让不同地方的项目都跑起来', 'y')]),
        ('传承点够开一项永久传承，也能用在省份的效率项目。你先花在哪？', 'LEGACY ECO',
         [('开传承，想给这局留一个一直有效的方向', 'r'), ('补省份，眼前这个地方正等着发展', 'g')]),
        ('研究给出文明优势点。你先选能接上首都计划的，还是试一次之前没点过的经济优势？', 'TECH CAP',
         [('接首都计划，想把已经开始的项目一路做完', 'q'), ('选新的，想看这局能不能长出另一套发展方式', 'i')]),
    ]),
    ('政体和角色的游戏菜单', '以称谓、科技条件、定制旗色比较玩家兴趣。', [
        ('新科技让政体选页多了一项。你先保留已经玩惯的政体，还是看看切换后游戏里的称谓和效果？', 'RULER GOV TECH',
         [('保留，想把原来的这条发展线走完', 'g'), ('换一次，想看看面板和称谓哪里会变', 'i')]),
        ('在游戏的政体面板看到一个选项还锁着。你现在去找先决科技，还是先把已能用的政体弄熟？', 'RULER GOV TECH',
         [('先查条件，好奇它还缺科技树哪一项', 'p'), ('先玩现有，想把当前的面板读顺', 't')]),
        ('编辑器中，文明的旗子和政体资料都能设。第一笔你先画这面旗，还是先定开局用的政体？', 'UPDATE GOV WORKSHOP',
         [('先做旗，想让文明在地图上一眼就认得出', 'a'), ('先定政体，我想先把故事设定成形', 'r')]),
    ]),
    ('自己做个开局', '以本体编辑器的模板、分配和触发器进行取舍。', [
        ('做 1440 年改编图时，你先用文明模板放好省份，还是从原图里逐块修改？', 'SCENE UPDATE',
         [('用模板，想先有个完整底图再试玩', 'q'), ('逐块改，想让每个地方都符合这次设定', 'i')]),
        ('编辑器能只分配中立地。你开着保护原地图，还是关掉重新排列这张自制剧本？', 'UPDATE EVENT',
         [('开着，先看看添几个地区会发生什么', 'f'), ('关掉，想亲手画一版全新的起点', 'i')]),
        ('为自制剧本加一件经营任务。你想让它在人口达标时出现，还是等某种货的产量够了再出现？', 'EVENT UPDATE WORKSHOP',
         [('看人口，想把小镇长大写进故事', 'g'), ('看产量，想设计一个清楚的生产目标', 'p')]),
    ]),
    ('本体今日想玩哪种节奏', '使用混沌时代与正常单人的实装开关。', [
        ('开局能选混沌时代，中途换文明。今天你想开它，还是从头到尾跟同一个文明？', 'UPDATE BUILD STEAM',
         [('开它，想体验同一张图上的不同身份', 'i'), ('不开，想看一个文明一路长到什么样', 'g')]),
        ('混沌时代换人的间隔可调。你缩短间隔，多看不同地图块，还是拉长时间经营一会儿？', 'UPDATE',
         [('缩短，想多看看几处之前没待过的地方', 'w'), ('拉长，我想看手头这几项建设先完成', 'y')]),
        ('现在可以开档前直接加文明。你只换地图上的这一个点，还是进编辑器认真做成自己的剧本？', 'UPDATE WORKSHOP',
         [('开局先加一个，今天就想玩一下试试', 'i'), ('去编辑器，想做成下次还能接着改的图', 'y')]),
    ]),
    ('拿面板核对时先看谁', '在实际研究、预算和地图界面做轻量选择。', [
        ('建设费突然高了一截。你先在预算里查哪项涨了，还是去一个正在建设的省看细项？', 'BUDGET BUILDING',
         [('先查预算，想弄清影响的是一项还是好几项', 'p'), ('先看那省，想拿一个手上的项目核对', 'f')]),
        ('想在同一套本体剧本复盘资源，你换一块省份，还是留同一省改这次的发展顺序？', 'SCENE ECO RESOURCE',
         [('换省，想看看换特产以后哪里最不同', 'w'), ('留同一省，想把两个建设顺序的效果看清', 'f')]),
        ('工坊页一边是新开局场景，一边是地图和旗帜。周末只试玩一个，你先下哪个分类？', 'WORKSHOP STEAM',
         [('试场景，想看看别人的开局目标怎么写', 's'), ('看地图旗帜，想找一种更喜欢的画面', 'a')]),
    ]),
    ('记得哪一种开局', '回顾本体剧本跨度和文明起点。', [
        ('195 年汉末和 1440 年都开过。你更记得熟悉地名变成一格格，还是两张图上文明分布的差别？', 'LIST SCENE STEAM',
         [('记得汉末地名，一看就想到自己在哪块起步', 'r'), ('记得分布，不同时期看起来换了一张世界', 'w')]),
        ('从古代地图换去 1836 年，你最记得年代一下跳了很远，还是新局科技页多出了熟悉的设施？', 'SCENE TECH BUILDING',
         [('记得这个跨度，前后像换了两套故事', 's'), ('记得设施，突然有些建筑看名字就知道干嘛', 'p')]),
        ('混沌时代第一次换文明后，你最想回看原先养好的那一块，还是从新文明的位置接着逛？', 'UPDATE',
         [('看原来的地方，想知道它后来自己长成什么样', 'g'), ('看新地方，突然换了位置正好能认另一片图', 'w')]),
    ]),
    ('经济变化留在哪', '回顾产量、城建和反馈。', [
        ('第一次把省份特产做出规模，你最记得列表的产量变了，还是科技解锁那栋楼的时候？', 'ECO RESOURCE TECH',
         [('记产量，那是这省一笔笔养出来的', 'g'), ('记解锁，原来科技树里的名字终于能造', 'q')]),
        ('一局把金库养顺之后，你记得首都升了几次，还是终于不用老盯每月预算？', 'CAP BUDGET',
         [('记得首都，哪一级做了什么我挺清楚', 'g'), ('记得预算，收入和开支能接上才算成形', 'y')]),
        ('试过把金币分给不同省，回头你最想对照生产榜，还是重看地图上自己先经营的地方？', 'ECO BUDGET RESOURCE',
         [('看榜，想知道哪些省真的带了变化', 'f'), ('看地图，还想看看长起来的几个熟地方', 'h')]),
    ]),
    ('这次的文明怎么留下', '回顾文明形成、游戏政体和地图中的视觉身份。', [
        ('保存自己做的开局后，最想给朋友看的是旗帜在地图上的样子，还是试玩时出现的人口任务？', 'UPDATE EVENT WORKSHOP',
         [('给他看旗帜，我花了不少时间才改成那个样子', 'a'), ('给他看事件，想听他觉得任务出来得早不早', 'o')]),
        ('换过政体的旧档里，你先想起地图上这个文明的名字和旗子，还是玩着和上一局不同的地方？', 'GOV RULER UPDATE',
         [('记得旗名，那一局最有自己的味道', 'r'), ('记得玩法，我想把换完后的差别再试一次', 'f')]),
        ('回看文明优势时，你更容易想起第一次挑中的那项，还是几个后来能一起用的搭配？', 'TECH LEGACY',
         [('想起第一项，选下去像定了自己文明的方向', 'r'), ('想起搭配，几个加成能接到一起最有意思', 'b')]),
    ]),
    ('以后愿意重开的一局', '比较观察地图、编辑与旧档续玩。', [
        ('用过历史模板后，你更想回到真实年代熟悉它的原图，还是拿同一套省份重写一个开局？', 'UPDATE SCENE',
         [('回原图，想看看它和我改的地方差在哪里', 'p'), ('重写，想让同一批地方有不同的开头', 'i')]),
        ('有一张自制图终于能在正式版跑起来。回想起来，你最喜欢第一次看到色块成形，还是查到玩法能接着进行？', 'UPDATE WORKSHOP BUILD',
         [('看色块，之前脑子里的图终于能放在眼前', 'a'), ('确认能玩，觉得自己做的安排确实接得上', 'f')]),
        ('打完一段 1440 年长档，下一次最想复用熟悉的文明，还是用开局菜单加一个没玩过的？', 'SCENE UPDATE',
         [('复用老文明，想把第一次还没做完的事做下去', 'q'), ('加个新文明，想看看同样地图还有什么开法', 'i')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()], 'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Windows Steam《历史时代3》单人本体已开放的历史场景、经营和编辑功能作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.age-of-history-3', '历史时代3', ['steam-2772750'],
    'Steam Windows 正式单人本体（public 25930842）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 2772750，Windows 本体公开版 25930842（2026-10-14）。',
           '含官方剧本、科研/传承、省份经营、混沌时代和当前编辑菜单。',
           '不采用多人测试分支、Smaller Map 内容或《历史时代2》功能。'),
)]
