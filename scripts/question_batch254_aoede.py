"""Economy, campaign, and editor scenes for the standalone Age of Empires I remaster."""

from question_authoring import SIGNALS, pack


PREFIX = 'AOE1017900'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('BUILD', 'Xbox Game Studios：独立决定版 100.2.31845.0',
              'https://steamcommunity.com/games/1017900/announcements/detail/3898491924435359521',
              'publisher', ['Steam App 1017900', '2023-12-12 发布 100.2.31845.0'],
              '只用于版本边界；这次发布的服务改动不用于出题。'),
    reference('BRANCH', 'Steam 的 Windows 公开分支 build 12673858',
              'https://steamdb.info/app/1017900/depots/', 'store_build_history',
              ['Windows 原版决定版 public build 12673858'], '只核对当前公开构建。'),
    reference('SCOPE', 'Xbox Game Studios：第一代决定版发布说明',
              'https://www.ageofempires.com/news/announcing-age-empires-definitive-edition/',
              'publisher', ['收录一代原作与 The Rise of Rome 内容', '重画画面、新录制旁白及音效'],
              '与二代决定版 DLC Return of Rome 区分。'),
    reference('BASICS', 'Xbox Wire：一代决定版的城镇、升时代和经济',
              'https://news.xbox.com/en-us/2018/02/20/age-of-empires-definitive-edition-getting-started-tips/',
              'publisher', ['城镇中心排村民、房屋人口空间', '石器／工具／青铜／铁器时代',
                            '码头渔船、市场升级、第二座城镇中心'],
              '不使用军事建议、推荐打法或不稳定数值。'),
    reference('TIPS', 'World’s Edge：一代决定版和其他帝国时代的差异',
              'https://www.ageofempires.com/news/tips-tricks-play-aoe-de/', 'publisher',
              ['浆果和村民、食木石金、储藏坑和市场', '科技和界面与二代不同'],
              '只取游戏内经济规则。'),
    reference('MANUAL', '微软原版 PC 手册的经济、时代和胜利条件',
              'https://ftpmirror.your.org/pub/misc/ftp.atari.com/patches/ageofempires/AOE_Manual_EN.pdf',
              'official_manual_archive', ['粮仓和储藏坑接受的资源', '农业、市场、青铜政府中心',
                                          '渔船、贸易船、标准胜利与奇观'],
              '根据决定版官方入门、更新和 PC 实录核对适用规则，避开初版数值。'),
    reference('UPDATE', 'World’s Edge：决定版更新 38862',
              'https://www.ageofempires.com/news/aoede-update-38862/', 'publisher',
              ['农田建造、固体农田选项', '大陆与大小岛等地图', '地图、文明和经济差异'],
              '数值取正式游戏；题目只使用存在的设置。'),
    reference('TIMELINE', 'World’s Edge：决定版更新 46777',
              'https://www.ageofempires.com/news/aoede-update-46777/', 'publisher',
              ['结算统计与时间线', '农田和遗迹的游戏规则'],
              '不用过时的标题画面版本号；当前版本另按 BUILD 核对。'),
    reference('CAMPAIGN', '开发组访谈：一代决定版战役重制',
              'https://www.ageofempires.com/news/meet-team-cedric-van-de-sande-campaign-lead/', 'developer',
              ['战役叙事和提示在决定版有重制', '独立历史关卡与目标'],
              '不从其他系列版本推断任务条件。'),
    reference('EGYPT', '一代决定版 PC 实录：埃及崛起全关卡',
              'https://www.youtube.com/watch?v=MvkHuiwtWaI', 'firsthand_gameplay',
              ['Hunting、Foraging、Trade、A Wonder of the World', '本体关卡目的和面板'],
              '只使用原版重制的关卡、流程和可选操作。'),
    reference('FORAGE', '一代决定版 PC 实录：埃及崛起 Foraging',
              'https://www.youtube.com/watch?v=xpFuPC6L7aE', 'firsthand_gameplay',
              ['采集一关里储藏坑、粮仓和码头可安排先后', '浆果、木林与河岸'],
              '不需要采用实录作者推荐的位置。'),
    reference('SETUP', '一代决定版随机地图实机设置',
              'https://www.youtube.com/watch?v=uqD5FeWat9Q', 'firsthand_gameplay',
              ['随机地图、地图类型和大小', '地图显示、开始时代、游戏速度'],
              '设置选项以一代决定版为准，不使用对局胜法。'),
    reference('EDITOR', '《帝国时代：决定版》官方论坛玩家制图实录',
              'https://forums.ageofempires.com/t/painting-with-the-editor-a-map-design-article-for-aoe-de/35277',
              'firsthand_gameplay', ['决定版编辑器能绘制地形、设置地图和摆放物件'],
              '只使用一代决定版编辑器；不加入其他代的专用触发器。'),
    reference('EDTEST', '一代决定版编辑器实机：建立自定义场景',
              'https://www.youtube.com/watch?v=ml9nAfcPxpw', 'firsthand_gameplay',
              ['游戏内编辑工具可设置地形、玩家、单位并测试自定义场景'],
              '与原版手册的基础功能交叉，只用已确认在决定版保留的操作。'),
]


SLOTS = [
    ('埃及教程开场', '区分先交付当前目标和先把村庄搭起来。', [
        ('《埃及崛起》的采集关要建粮仓、储藏坑和码头。眼下木头够先盖一座，你先建哪个？',
         'EGYPT FORAGE', [('粮仓，先用上旁边的浆果', 'y'), ('储藏坑，先给那一片树林留个交木点', 'b'), ('码头，先把河边的任务做掉', 'q')]),
        ('埃及首关的食物目标还差一点。村民已经能继续采集，也能先补一座房屋。你怎么收尾？',
         'EGYPT BASICS', [('继续采到目标，先把这一关交掉', 'q'), ('先补房屋，再照自己的节奏把食物收齐', 'g')]),
        ('现在只开一局。你想回《埃及崛起》的采集关，还是从石器时代开一张随机图？',
         'EGYPT FORAGE SETUP', [('回采集关，按关卡目标建村和码头', 'q'), ('开随机图，先认一遍新村周围的地形', 'w')]),
    ]),
    ('石器时代的村庄', '区分缓解产出瓶颈、留建造余地和发展村民。', [
        ('石器时代刚出一个村民。附近有浆果，城镇旁也有树林。你先派他去哪？',
         'BASICS TIPS', [('去浆果旁，把下一批村民的食物先备起来', 'g'), ('去砍木头，先补手边的建造用料', 'y')]),
        ('城镇中心还在排村民，人口快满。缺木头的同时，你也够料盖一栋房子。先怎么安排？',
         'BASICS MANUAL', [('让一人先盖房子，把人口位空出来', 'q'), ('先让人交回木头，把下一轮用料一起安排', 'y')]),
        ('村民绕了好一段才把木头交回中心。你能在林边放储藏坑，木头也可以先留着。怎么做？',
         'MANUAL TIPS', [('盖储藏坑，少跑几趟交木头', 'y'), ('保留旧交木路线，先攒接下来要用的木头', 'h')]),
    ]),
    ('时代选择', '区分尽快升时代、先留村民和调整升时代前置。', [
        ('城镇中心已经能进工具时代，也能再招一名村民。你想先排哪个？',
         'BASICS MANUAL', [('先点工具时代，让新建筑早点开放', 'q'), ('先出一名村民，等经济多一个人再升', 'g')]),
        ('离工具时代只差一座前置。你已经有粮仓，储藏坑和码头都能建。先盖哪个？',
         'BASICS MANUAL', [('盖储藏坑，正好方便附近村民交木头', 'y'), ('盖码头，试一次靠河发展', 'i')]),
        ('城镇中心的铁器时代按钮亮了。现有市场科技也能研究，但这批资源只能先顾一头。怎么选？',
         'BASICS MANUAL', [('先点铁器时代，打开下一批建筑和科技', 'q'), ('先补市场的经济升级，把现有产出稳住', 'g')]),
    ]),
    ('工具时代的市场', '区分调整粮食来源、木材产出和市场研究。', [
        ('刚到工具时代，市场已建好。浆果快采完了，农田和木工科技都够先做。你选什么？',
         'BASICS TIPS MANUAL', [('在粮仓附近铺第一批农田', 'g'), ('先点木工，让伐木再快些', 'y')]),
        ('市场能点木工，也能点驯化，资源只够先研究一个。这轮你点哪项？',
         'BASICS MANUAL', [('先点木工，准备多做些木制建筑', 'y'), ('先点驯化，让现有农田更耐用', 'g')]),
        ('码头在附近，市场也已经开了。水里还有鱼，村边也能铺田。缺粮时想添哪种产出？',
         'BASICS MANUAL UPDATE', [('造艘捕渔船，接着从水里拿食物', 'i'), ('铺田，让目前那几名村民留在村边', 'y')]),
    ]),
    ('港口和贸易船', '区分选贸易货源、食物补给和开新路线。', [
        ('埃及的贸易关里，贸易船可以拿食物或木头换金，库存都够一趟。这轮你交哪一种？',
         'EGYPT MANUAL', [('拿食物，留木头修接下来的建筑', 'y'), ('拿木头，让村民留着他们刚收的粮', 'b')]),
        ('这座码头能造渔船，也能出贸易船。木头只够先开一项。你想怎么排？',
         'MANUAL BASICS', [('排渔船，先把眼前鱼群变成食物', 'g'), ('排贸易船，沿已经看到的码头换金', 'y')]),
        ('随机图上，旧金矿快采空。旁边还有一处能挖的矿，码头也能排贸易船。想先接哪边？',
         'MANUAL EGYPT', [('让村民转去旁边的金矿，照原来方式挖', 'h'), ('排贸易船，试试把别的资源换成金', 'i')]),
    ]),
    ('随机地图设置', '区分探索地形、调整开局方式和熟悉地图。', [
        ('单人随机地图可以选大陆或大岛。都玩过之后，只开一局，你会挑哪张？',
         'SETUP UPDATE', [('选大陆，回去试自己熟悉的村庄开局', 'h'), ('选大岛，这局顺着没走过的海岸发展', 'w')]),
        ('和电脑打随机图。开始时代可选石器或工具，你想从哪一步开始？',
         'SETUP BASICS', [('从石器开始，慢慢把第一座村养起来', 'g'), ('从工具开始，早点试市场和农田', 'i')]),
        ('单人随机图的地图显示能选正常迷雾，也能选已探索。还没开局，你会用哪种？',
         'SETUP MANUAL', [('用正常迷雾，让村民和船自己揭地图', 'w'), ('用已探索，开局就能安排村和资源点', 'y')]),
    ]),
    ('第二座城镇中心', '区分扩张起点、经营已有村和选择资源。', [
        ('到了青铜时代，也建好政府中心。木头够第二座城镇中心，林边和新资源区都能放。你选哪儿？',
         'BASICS MANUAL', [('放旧村附近，两个中心继续照顾同一片村庄', 'g'), ('放新资源区，给那一头开一条发展线', 'w')]),
        ('第二座中心已经建好。它能排村民，旁边也可以加房屋。人口还留几格，你先点哪个？',
         'BASICS MANUAL', [('先在新中心排村民，把队列用起来', 'q'), ('先加房屋，给接下来的两个队列留空间', 'y')]),
        ('青铜时代的旧村农田和人口够用。政府中心已开，可以做第二个中心，也能先补市场升级。你选什么？',
         'BASICS MANUAL', [('直接建第二个中心，开始经营一座新村', 'w'), ('先升级市场，继续养眼前这座村', 'g')]),
    ]),
    ('一代场景编辑器', '区分地形塑造、玩家设置与边玩边改。', [
        ('你在一代场景编辑器刚开了空白图。先画河和树林，还是先摆起点的城镇中心？',
         'EDITOR EDTEST MANUAL', [('先画河和树林，再按地形排开局', 'a'), ('先摆城镇中心，再给起点配资源', 'y')]),
        ('自制场景已经放好两边的村民。你想先改玩家初始资源，还是在地图上另放一处资源？',
         'EDITOR EDTEST MANUAL', [('改初始库存，试一试不同的起步速度', 'i'), ('放一处地图资源，让两边之后能去找', 'y')]),
        ('下一局随机图想做个小改动。地图大小和开始时代都能改。你先动哪个？',
         'SETUP BASICS', [('换张更大的图，看看资源怎么分布', 'w'), ('地图不变，换个开始时代试开局', 'i')]),
    ]),
    ('回看埃及战役', '区分历史叙事、第一次懂机制和阶段收获。', [
        ('你玩过《埃及崛起》的采集关和贸易关。想到这套教程，更想回哪一关？',
         'EGYPT FORAGE CAMPAIGN', [('回采集，看看尼罗河旁从几个人盖出村的过程', 'g'), ('回贸易，再走一趟拿资源换金的水路', 'w')]),
        ('你看过《埃及崛起》的战役说明，也照提示做过关卡目标。重开时更想找回哪种感觉？',
         'CAMPAIGN EGYPT', [('把这一关放回整个埃及故事里再看一遍', 's'), ('自己把这关列的目标一个个做掉', 'q')]),
        ('你完成过埃及的奇观关。回想这段，最想再看的是攒齐用料那刻，还是成品出现在地图上那刻？',
         'EGYPT SCOPE MANUAL', [('看仓库里终于攒齐那批料', 'g'), ('看奇观盖完的样子和周围的村庄', 'a')]),
    ]),
    ('回看结算统计', '区分验证变化、记录进度和回想过程。', [
        ('对电脑的一局打完，可以看结算数据，也能翻时间线。你通常先看哪个？',
         'TIMELINE SETUP', [('先看统计，确认哪些投入变成了产出', 'f'), ('先翻时间线，回想这局前后发生了什么', 's')]),
        ('你打完一局，感觉后半段村子才长起来。结算想先看最后的统计，还是整段时间线？',
         'TIMELINE BASICS', [('看最后的统计，确认两个城镇带来的变化', 'f'), ('看时间线，找村庄开始发展起来那一截', 'g')]),
        ('你玩过从石器时代开局，也从工具时代开过图。要比较两局，最想对照什么？',
         'SETUP TIMELINE BASICS', [('对照时间线，看两个开局在哪里走出了差别', 'f'), ('对照地图，回想哪张图值得自己再探索', 'w')]),
    ]),
    ('回看制图和世界', '区分地图成品、试玩反馈和重制画面。', [
        ('你在编辑器画过一段河岸，也在自己的图上盖过码头。最想重看哪一幕？',
         'EDITOR EDTEST BASICS', [('缩放地图，看画好的河岸和树林', 'a'), ('重开试玩，看看村民按自己画的路怎么走', 'f')]),
        ('你看过同一段一代战役的旧画面，也玩过决定版。再打开重制版，更想留心什么？',
         'SCOPE CAMPAIGN', [('听重新录过的旁白，看看原来的故事怎么讲', 's'), ('放大看重画过的城镇和地形', 'a')]),
        ('你在大岛随机图靠岸建过村，也出过第一艘渔船。回想开局，最想再看什么？',
         'SETUP UPDATE BASICS', [('顺着海岸看一遍老村和码头怎么挨着', 'a'), ('再走一遍第一艘船找到新渔点的过程', 'w')]),
    ]),
    ('记住的村庄发展', '区分观察产出、积累建设和基地布局。', [
        ('从石器时代的小村玩到铁器时代，看着同一块地慢慢变了。哪个变化最值得留一眼？',
         'BASICS SCOPE', [('第一片农田替上了采完的浆果', 'g'), ('不同年代的城镇建筑在同一块地上换了样', 'a')]),
        ('你既用过市场升级，也看到贸易船把金送回来。回想这局，最记得哪一笔进账？',
         'MANUAL BASICS EGYPT', [('市场升级后，原来的村民慢慢交回更多资源', 'g'), ('船靠回码头，看到金从另一座港口换回来', 'f')]),
        ('你记得一处老城养了很久，也记得后来在别处放下第二个中心。再打开那张图，想先回哪里？',
         'BASICS MANUAL', [('先看最早那批房屋和城镇中心', 'h'), ('先看第二座中心周围后来长出了什么', 'g')]),
    ]),
]


def authored_slot(number, scene, design_purpose, rows):
    variants = []
    variants_with_keys = zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)
    for index, (variant_key, (text, refs, choices)) in enumerate(variants_with_keys):
        start = (number + index - 1) % len(choices)
        ordered = choices[start:] + choices[:start]
        variants.append({
            'key': variant_key,
            'text': text,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in refs.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': design_purpose,
            'interpretation_boundary': '只按自己体验过的一代独立决定版画面和可用操作作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.age-of-empires-definitive-pc', '帝国时代：决定版', ['steam-1017900'],
    'Windows 一代独立决定版 · 单人',
    [authored_slot(i, *row) for i, row in enumerate(SLOTS, 1)],
    notes=(
        'Steam App 1017900，Windows 公开 build 12673858，版本 100.2.31845.0。',
        '本作是第一代独立决定版，收录 The Rise of Rome；范围不含二代、二代的 Return of Rome 或模组。',
        '涉及一代自带的埃及教程、随机图、经济和地图编辑器。可用同题位的其他已体验情境换题。',
    ),
)]
