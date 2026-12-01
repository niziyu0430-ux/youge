from question_authoring import SIGNALS, pack


PREFIX = 'TFM800270'
RULES = 'https://fryxgames.se/wp-content/uploads/2023/04/TMRULESFINAL.pdf'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Artefacts Studio Windows 本体简中页', 'https://store.steampowered.com/app/800270/terraforming-mars/?l=schinese', 'developer', '2018 年原生数字版、公司与项目、本地和在线、111 篇简中评测。', '官方无中文游戏界面。'),
    reference('BUILD', 'Steam Windows public 23562526', 'https://steamdb.info/app/800270/depots/', 'store_build_history', '2026-06-09 Windows 默认构建。', '不将其解释为实体桌游或其他数字实现。'),
    reference('PATCH', 'Twin Sails 2.11.6.3459/886 已发布更新', 'https://steamdb.info/patchnotes/23562526/', 'developer', '当前版本、读档与在线修复。', '只采用本体内容。'),
    reference('NEWS', 'Twin Sails 当前数字版新闻', 'https://steamcommunity.com/app/800270/allnews', 'developer', '扩展独列，2026 新增长式开局有三张公司可选，Prelude 部分仅在扩展启用。', '不使用付费扩展带来的前奏牌。'),
    reference('ADAPT', '原发行 Asmodee 数字版玩法说明', 'https://account.asmodee.net/en/game/TerraformingMars', 'developer', '单人 14 世代、企业时代、本地电脑和多人、改造评分及项目。', '按 Steam Windows 数字版功能。'),
    reference('DRAFT', 'Asmodee 正式轮抽更新和局势界面', 'https://store.steampowered.com/oldnews/?appgroupname=Terraforming+Mars&appids=800270&enddate=1577865600&feed=steam_community_announcements&l=schinese', 'developer', '轮抽先选四张再决定每张 3 MC 是否购买，按钮看局势、标签与竞争进度。', '第一世代不做轮抽。'),
    reference('HISTORY', 'Twin Sails 单人历史与卡牌目录公告', 'https://store.steampowered.com/news/posts/?appids=800270&enddate=1690186396&feed=steam_community_announcements', 'developer', '单人历史、Compendium、牌堆计数、地块奖励弹窗。', '使用正式 2.0.1.12595 及以后仍有功能。'),
    reference('MODE', 'Asmodee 明确区分单人本体 14 代与扩展', 'https://store.steampowered.com/news/posts/?appids=800270&enddate=1636384539&feed=steam_community_announcements', 'developer', '基础单人 14、前奏启用才为 12。', '不采用另一个 TR63 变体。'),
    reference('MAP', 'FryxGames 原版 Tharsis 图例及指标', RULES + '#page=4', 'developer', '原版海、绿地、城市、六角格奖励、氧温轨与评分。', '数字界面与操作以实机和更新为准。'),
    reference('ERA', 'FryxGames 原版公司和六项资源规则', RULES + '#page=6', 'developer', '公司开局、资源、企业时代、钢建筑／钛太空。', '含旧桌游入门解释，数字版本另核。'),
    reference('PLAY', 'FryxGames 原版回合行动与项目', RULES + '#page=9', 'developer', '行动顺序、项目标签、标准项目、买牌、蓝牌行动。', '抽卡与按钮按数字版说明。'),
    reference('SCORE', 'FryxGames 原版里程碑、奖项与末轮计分', RULES + '#page=11', 'developer', '市长、园丁与规划者、奖项资助、终局相邻绿地和改造分。', '只依据基础 Tharsis，独立扩展新标记不使用。'),
    reference('HELP', 'Twin Sails 年代、标准规则与规则菜单帮助', 'https://asmodee.helpshift.com/hc/en/48-terraforming-mars/faq/408-where-can-i-read-the-rules-of-the-game/?contact=1&l=en', 'developer', '主菜单和游戏中都有完整规则，三种官方变体。', '只使用游戏自带选项。'),
    reference('CORP', '本体原版公司卡图快速核对', 'https://www.ludex.dev/terraforming-mars/cards/', 'firsthand_gameplay', 'Ecoline 绿地费用、Helion、CrediCor 与 Tharsis Republic 原卡。', '取基础本体公司下的原卡片，不混改版。'),
    reference('PC', '原版 Windows 数字游戏试玩', 'https://www.youtube.com/watch?v=37-CkhMdTEI', 'firsthand_gameplay', '原版项目、地图、绿地和氧温、资源生产。', '故事只限游戏内。'),
    reference('CN', 'PC Steam 中文实际游玩与三个译名', 'https://www.bilibili.com/video/BV1sY4y1H7qM/', 'firsthand_gameplay', '同作数字版使用殖民火星和重塑火星，并展示单人十四代。', '中文用名与规则证据，不等于内置中文。'),
    reference('ALTNAME', '数字版中文社区用名改造火星', 'https://www.bilibili.com/video/BV1Zx42117dQ/', 'firsthand_gameplay', '明确以殖民火星或改造火星指同一 Steam App 的数字本体。', '不要求安装中文翻译模组。'),
]


SLOTS = [
    ('第一手项目配哪家公司', '用本体企业专长和起手项目给开局选择。', [
        ('开局抽到 Ecoline 和 Tharsis Republic。手里有几张植物和城市牌，你想从便宜一点的绿地做起，还是先跟着城市走？', 'CORP ERA ADAPT',
         [('选 Ecoline，我想先把植物攒成绿地', 'w'), ('选 Tharsis，铺第一座城市后还能接着做市政项目', 'g')]),
        ('新档能选现金多的 CrediCor，也能选热量能抵钱的 Helion。今天你先试谁？', 'CORP ERA ADAPT',
         [('选 CrediCor，想开场就有空间挑贵项目', 'g'), ('选 Helion，想体验热量当钱花的账怎么记', 'i')]),
        ('本体单人有 Extended Start，可从三家公司里挑。你开这个选项，还是沿用普通的二选一？', 'NEWS ADAPT MODE',
         [('开三选一，想按这手牌慢慢挑更合的公司', 'q'), ('照旧二选一，照发到什么就从哪里做起', 'i')]),
    ]),
    ('这轮研究买几张', '以轮抽和购买的两个操作构造选择。', [
        ('研究发来四张牌，每张要花 3 MC 留下。你买一张马上能做的，还是再付钱留两张下几代可能有用的？', 'DRAFT PLAY PC',
         [('只买眼前的，先把剩下的钱留给行动', 'r'), ('多留几张，后几代到了条件就能接上', 'y')]),
        ('轮抽里一张建筑牌正合你用，另一张科学牌正合下一家的计分。你先留下自己要的，还是留下不给他？', 'DRAFT ADAPT PLAY',
         [('留自己的，想让这手已有的牌早点接上', 'g'), ('留科学牌，想先照顾一下整桌的分差', 'q')]),
        ('买牌前能点 View Game State。你先去标签页数一遍已出的科学牌，还是直接照眼下的手牌买？', 'DRAFT HISTORY',
         [('先查标签，想知道买进来能不能立刻接上', 'q'), ('直接买，先把刚想到的项目接下去', 'i')]),
    ]),
    ('这代的资源先换什么', '用本体热量、植物与矿产等虚拟资源分配。', [
        ('植物够铺一片绿地，热量也够升一次温。两个指标都还没满，你先按哪个按钮？', 'MAP ERA PLAY',
         [('先铺绿地，这一代想把地图上留的位置用掉', 'c'), ('先升温，想让还卡着温度的牌早点能出', 'q')]),
        ('用 Helion 时热量能当钱。你现在用它付项目，还是留下来推还没到顶的温度？', 'CORP ERA PLAY',
         [('当钱付，想让现在这张牌开始有收益', 'g'), ('留下升温，手里的钱等生产后再算', 'y')]),
        ('手里有建筑牌和太空牌，钢和钛都积起来了。这回合先用钢做一张建筑，还是用钛拿下太空项目？', 'ERA PLAY PC',
         [('先用钢，想把已经在走的建筑线补上', 't'), ('先用钛，想趁手头够把太空计划落地', 'g')]),
    ]),
    ('地块弹窗亮起不同奖励', '利用原版 Tharsis 法定格、海旁奖励与终局城市计分。', [
        ('城市有两个合法位置。一格的放置奖励送牌，另一格旁边有两片绿地。你选哪边？', 'MAP SCORE HISTORY',
         [('选抽牌的位置，想先看看新牌能做什么', 'i'), ('选靠绿地的位置，这张图的城市分更有把握', 'q')]),
        ('选海洋格时，一处靠已有海洋，另一处地块上印着植物奖励。你拿眼下的海旁金币，还是想多拿植物？', 'MAP HISTORY PC',
         [('靠已有海，下一手项目正好缺一点钱', 'r'), ('选植物奖励，想多攒一片将来铺的绿地', 'y')]),
        ('你没有能打的绿地牌，但植物够了。你先在能合法铺下的城市旁放绿地，还是留植物给下一代？', 'MAP PLAY SCORE',
         [('先铺，那座城市旁的这个格子一直想用', 'g'), ('再留一代，想看看新一轮地图会多出什么', 'y')]),
    ]),
    ('里程碑和奖项先管哪个', '本体原地图三类里程碑和后续奖项监视。', [
        ('在 Tharsis 已经有三片自己的绿地，园丁也没被领。你先付钱认领，还是拿同一笔钱做一张生产牌？', 'SCORE DRAFT ADAPT',
         [('先认领，三片地好不容易凑齐了', 'b'), ('先生产，想让这笔钱在后几代继续回来', 'y')]),
        ('你暂时是科学标签最多的人。你出钱资助科学家奖，还是留钱等其他人下一代怎么走？', 'SCORE DRAFT ADAPT',
         [('现在资助，愿意围着现有标签继续做', 'k'), ('先等，想再看一代他们是不是也在攒', 'q')]),
        ('鼠标移到市长里程碑，能看到各公司离三座城市还有多少。你先查进度再决定，还是直接做原先打算的项目？', 'SCORE DRAFT',
         [('查进度，想知道还有多少空档可以赶', 'q'), ('先做项目，这一代更想把自己的牌用起来', 'g')]),
    ]),
    ('公司行动和出牌怎么排', '用本体蓝卡、标准项目和轮内界面约束。', [
        ('一张蓝卡这代还能用，另一张手牌也能马上做。你这一手就把两样做完，还是先做一样让下家行动？', 'PLAY ADAPT PC',
         [('两样一起做，手头顺就接着做完', 'g'), ('先做一样，留一点余地看牌桌怎么变', 'i')]),
        ('玩到三项改造还没全满，项目卡却暂时都卡条件。你用通用的标准项目做一项，还是存钱等下一代研究？', 'MAP PLAY DRAFT',
         [('做标准项目，现在这项就能推进', 'g'), ('存钱等研究，想看看还有什么选择会来', 'y')]),
        ('打科学牌触发 Mars University，可选择换一张手牌。你换掉这局很难用的牌，还是保留手里的整套？', 'NEWS DRAFT PLAY',
         [('换掉，趁这次看看能不能摸到马上能做的', 'i'), ('保留，虽然现在用不上，几张还正好能接', 't')]),
    ]),
    ('基础单人只剩几代', '明确无扩展 14 代，用三指标分配单人资源。', [
        ('单人第 13 代，海还缺一片，温度也差一格。你先用已有钱铺海，还是先用已攒够的热量补温度？', 'ADAPT MODE MAP PC',
         [('先铺海，想把一个快满的指标先划掉', 'g'), ('先升温，想看看剩下的钱能给海留多少', 'r')]),
        ('单人第 14 代，最后一项改造还没满，手里也有能加分的项目。你把最后一笔钱留给达标，还是试着先做分数项目？', 'ADAPT MODE PLAY SCORE',
         [('先达标，这一轮想先把三条线全填满', 'q'), ('先做分数项目，想最后一代也跑得顺一点', 'k')]),
        ('上次基础单人到 14 代还差一点。你先看单人历史的结果，还是直接换另一家本体公司再来？', 'HISTORY MODE ADAPT',
         [('看历史，想认清上次结束到底差在哪里', 'q'), ('换公司重开，想感觉一下完全不同的开局', 'i')]),
    ]),
    ('先查电子版哪个页面', '利用平板之外的 Steam 实机目录、规则、统计。', [
        ('这轮买牌前不确定一个标签条件。你打开卡牌目录查原卡，还是先回局势页翻自己已打的卡？', 'HISTORY DRAFT PLAY',
         [('查原卡，想把这句话的要求读明白', 'q'), ('翻自己打的牌，先看现在够不够', 'r')]),
        ('一张事件牌结算完了，你有点忘记它当时做了什么。你回看已出事件，还是继续把剩下一行动打了？', 'HISTORY PLAY',
         [('回看事件，想把刚发生的变化接起来', 'q'), ('先打下一行动，不想在选择已经做好时停住', 'g')]),
        ('牌堆计数已经不多。你先看游戏规则页确认终局要看什么，还是先回板上核对三项改造的进度？', 'HISTORY HELP MAP',
         [('先翻规则，居然有点忘了什么时候结算', 'q'), ('先看三条进度，地图现在变成什么样更要紧', 'r')]),
    ]),
    ('这局火星最后留下什么', '回忆自己的城市、地貌和结算的不同感受。', [
        ('第一次把海洋、氧和温度都推到顶。你更记得面板三项终于全满，还是最后地图已铺成的样子？', 'MAP ADAPT CN',
         [('记得三条满格，先前就想把这三个目标做完', 'g'), ('记得地图，地上已经从红色铺出好多别的颜色', 'w')]),
        ('自己的几座城市旁边布满绿地。你记得更清楚的是地图的形状，还是到结算才知道它们能加多少分？', 'MAP SCORE HISTORY',
         [('记得形状，拼到最后这块地方自己都想多看一眼', 'c'), ('记得分数，上次就是在结算才看清差在哪', 'q')]),
        ('海旁奖励弹窗里第一次跳出额外金币。你更记得这个小规则，还是自己挑了那一格后又往哪儿铺？', 'MAP HISTORY PC',
         [('记得弹窗，一看就知道多出来的金币从哪来', 'q'), ('记得铺的方向，最后这一片地是慢慢连上的', 'c')]),
    ]),
    ('公司玩出手感靠什么', '回望本体出生经济、贴标签与后期付款方式。', [
        ('用 Ecoline 的那一局，你更记得植物生产慢慢涨了，还是提前在地图上铺下的第一片绿地？', 'CORP ERA MAP',
         [('记得生产，看着储量一轮多过一轮挺舒服', 'y'), ('记得第一片地，终于看见那副牌变成了一个格子', 'g')]),
        ('用 Helion 到后半局，你更记得可以用热量做项目，还是最后决定把热量留着补温度那次？', 'CORP ERA PLAY',
         [('记得拿热量付钱，少费一次现金特别有意思', 'i'), ('记得留着升温，这条进度不想拖到最后', 'q')]),
        ('有场用企业时代的局，生产铺起来很晚。回想起来更记得后来收入有多明显，还是前几轮一直省钱的过程？', 'ADAPT ERA PC',
         [('记得收入，看到面板变化就知道这条路走通了', 'g'), ('记得省钱，前几轮怎么攒的下次还想用', 'y')]),
    ]),
    ('对手做了什么让你记住', '回顾奖项、轮抽和电脑或真人的已有模式。', [
        ('你曾在还来得及的时候抢下园丁。现在更记得终于贴上三片绿地，还是比对手早一步点到里程碑？', 'SCORE MAP DRAFT',
         [('三片绿地，整张图都有自己做的东西', 'c'), ('早一步点到，那笔钱留下来果然用得上', 'q')]),
        ('你曾出钱资助奖项，最后赢家却换了个人。你更记得分差最后变了，还是想回看他从哪一代开始赶上来？', 'SCORE DRAFT ADAPT',
         [('记得最后谁拿分，桌上的结果很出乎意料', 'a'), ('想看中间变化，下回想更早认出它往哪边走', 'q')]),
        ('用轮抽玩过以后，你更喜欢接住上家没要的意外牌，还是那次把同一类项目一张张留到手里？', 'DRAFT PLAY',
         [('喜欢意外牌，拿下来经常能想出个新方向', 'i'), ('喜欢凑出同一类，几张能互相接起来更满意', 'b')]),
    ]),
    ('为什么又开一局数字版', '回顾单人历史、项目目录和结算读数。', [
        ('单人历史里终于多了一次 14 代内成功。你更记得历史那个结果，还是最后刚刚好凑齐三项改造的时刻？', 'HISTORY MODE ADAPT',
         [('历史结果，之前就想把那一行填上', 'b'), ('最后那一下，看见进度够了才终于松气', 'a')]),
        ('结束后查过 Compendium。你更记得替旧项目找到了规则解释，还是顺手看到一张很想下次试的新牌？', 'HISTORY PC',
         [('记得解释，终于知道为什么那时能出这张牌', 'q'), ('惦记新牌，下局发到时一定想试一下', 'i')]),
        ('一场在 Tharsis 赢了以后，你更愿意再试同一家公司的计划，还是换一家看看这张图会盖成什么样？', 'MAP CORP ADAPT',
         [('再用同家，手上这一套还有地方想做好', 'p'), ('换家公司，同张图换个开头会有不一样的格局', 'w')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        key = 'primary' if index == 0 else f'alt-{index}'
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
            'interpretation_boundary': '按 Steam Windows《殖民火星》数字本体作答。题中的单人挑战指原版 14 世代，不含付费扩展。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.terraforming-mars', '殖民火星', ['steam-800270'],
    'Artefacts Studio Steam Windows 数字本体 2.11.6.3459/886（public 23562526）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam 官方名 Terraforming Mars，中文 PC 玩家用名《殖民火星》《重塑火星》《改造火星》；原生无官方中文界面。',
           '题目只用基础 Tharsis、原版公司、电子目录和历史、免费本体轮抽与 14 世代单人规则。',
           'Extended Start 指本体可选三家公司。Prelude、Venus、Colonies、不同扩展地图、TR63 或实体桌游独有功能不在题面。'),
)]
