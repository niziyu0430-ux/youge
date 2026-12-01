"""Super Mega Baseball 3 on Steam, app 988910."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/988910/Super_Mega_Baseball_3/?l=schinese'
FAQ = 'https://steamcommunity.com/app/988910/discussions/0/2935742047962155816/?l=english'
UPDATE = 'https://steamcommunity.com/app/988910/announcements/'
ART = 'https://www.youtube.com/watch?v=0bxyPcYS1D0'


def source(key, title, url, fact, limit, kind='official_product'):
    return dict(id=f'SMB3_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam · Super Mega Baseball 3 原生 PC',
           STEAM, '2020 原生 PC，离线有球团、球季、淘汰和表演赛；支持本地协作、选场与编辑联盟。简中页面为英文品牌，原生仅英语。',
           '旧目录保存 92 篇简中评测。只用三代本体，不使用 SMB4 的 Shuffle Draft 或历史真人名单。', 'official_store'),
    source('EA', 'EA · Metalhead 三代产品',
           'https://careers.ea.com/games/super-mega-baseball/super-mega-baseball-3',
           '三代有球团、不同场景灯光、球员特性和指定打击，新增球团经营。',
           '题面以本地玩家亲身经历为准；不依赖在线排名。'),
    source('FRANCHISE', 'Metalhead 设计作者 · 三代球团与年龄',
           'https://news.xbox.com/en-us/2020/05/21/designing-franchise-mode-super-mega-baseball-3/amp/',
           '球团包含有限工资空间，自由球员招放、成长、老化以及退休，并有独立的球员培养机会。',
           'Xbox Wire 是创作者自述，实际 PC 模式由 Steam 本体及开发者 FAQ 互证。只问虚拟球团的判断。', 'developer'),
    source('FAQ', 'Metalhead · 三代玩家常见问题',
           FAQ, 'Standard 与 Custom 有各自设置；只管一个球队的球团可本地协作打 CPU；球团没有交易和全明星赛；名单有自由球员；有培养费和状态。',
           '不把网友需求当成已实装；不套用四代的角色特性化学反应与 Shuffle Draft。', 'developer'),
    source('UPDATE', 'Metalhead · Steam 更新 6 的离线比赛配置',
           UPDATE, 'Custom 的球团、球季、淘汰模式可设人控队的开局名单，支持观看电脑对局，也可模拟并晚些接着看。',
           '按模式已支持的本地控制前提，不默认所有标准模式都能控制多支球队。', 'developer'),
    source('PRACTICE', 'Metalhead · 更新 6 的练习',
           'https://store.steampowered.com/oldnews/?appgroupname=Super+Mega+Baseball+3&appids=988910&feed=steam_community_announcements',
           'Practice 可连续只投或只打；投手不疲劳，Mojo 与 Fitness 不跟比赛变化。',
           '不是完整球季、不会写成跑垒或守备的独立练习模式。', 'developer'),
    source('STATS', 'Metalhead · 更新 6 的 Player Career 和历史成绩',
           'https://store.steampowered.com/oldnews/?appgroupname=Super+Mega+Baseball+3&appids=988910&enddate=1772352000&feed=steam_community_announcements',
           '球团可查看最近 10 季的球队积分和季后赛对阵、球员各季及生涯统计，以及本垒打、打点、三振等历史榜。',
           '跨更新的旧档从安装该更新时起累计，不保证能回看之前的每场。', 'developer'),
    source('EGO', 'Metalhead · PC 的整体与四分项 Ego',
           'https://steamcommunity.com/app/988910/discussions/0/3086646248540165011/',
           'Ego 可设整体难度，或拆成投球、打击、守备与跑垒分别设。',
           '仅用虚拟参数和游戏控制，不提供现实训练或数值最优解。', 'developer'),
    source('PARKS', '本体实录 · 三代 14 座球场',
           'https://www.youtube.com/watch?v=jWdu51T-cOw',
           '原版可见 Apple Field、Sakura Hills、Bingata Bowl、Red Rock Park、Shaka Sports Turf、Motor Yard 等球场。',
           '球场中文说明是题内描述，不假定队伍默认主场对应其他版本。', 'firsthand'),
    source('ART', '三代自建联盟实录 · 球衣、名称和主场',
           ART, '玩家展示三代内置编辑器制作自有球队名称、球衣、标志和既有球场搭配。',
           '只使用原生 UI 的普通球队编辑，不把玩家自建的队伍写成游戏预设。', 'firsthand'),
    source('LINEUP', 'Steam 三代实录 · 开赛前名单的球员状态',
           'https://steamcommunity.com/app/988910/discussions/0/2279330983548157635/',
           '球团 Play Game 前能看到状态并调整阵容。球员退休和离队后也会有新签入对象。',
           '后续更新改变了部分退休/离队条件；只问人选与屏幕，不用年龄算概率。', 'firsthand'),
    source('DESIGN', 'Steam · 简体产品内容与队伍自定义',
           'https://store.steampowered.com/app/988910?l=schinese',
           'PC 基础版说明联盟能改赛季和玩法结构、队名、队标、制服、球员姓名与外观；标准季赛和淘汰赛锁定球员属性。',
           '编辑器可选既有场地，不能自建球场和任意编辑职业档中的标准球员。', 'official_store'),
    source('SERVICE', 'EA · 旧平台退场条目',
           'https://careers.ea.com/legal/service-updates/r-z',
           '所见的三代旧服务记录是 Luna+，同页另有二代含 Steam 的记录。',
           '此处不推演三代 Steam 的实时匹配状态，本题所用本地入口另据 Steam 和开发者报道。', 'official_support'),
]


GROUPS = [
    ('开始这一档想玩多长', '在三代实际模式和标准、自定义赛程之间做选择。', [
        ('球团或单季', '你准备带一支队。想开跨赛季的球团档，还是只打一季就看最后名次？',
         [('开球团，想看球员好几个赛季后会变成什么样', 'g'), ('打一季，想先完整走完一张赛程表', 'f')], 'STORE FRANCHISE'),
        ('标准淘汰赛或自定义', '只想打一轮淘汰赛。你用标准阵容马上开，还是先改自定义的对阵？',
         [('直接开，想用原有球队试试能走几轮', 't'), ('先改对阵，想安排一些平时碰不到的组合', 'creative_edit_trial')], 'STORE DESIGN UPDATE'),
        ('内置队伍还是自己带进球季', '新开自定义球季。你继续用熟悉的原队，还是换一支亲手配过队徽和球员的队？',
         [('用原队，想知道熟球员会怎么打完新赛程', 'r'), ('换自建队，想看看自己搭起来的名单能不能配得上这套衣服', 'creative_edit_trial')], 'DESIGN ART'),
    ]),
    ('名单里先处理什么', '只用球团状态栏、名单和自由球员。', [
        ('签现成人选或留培养空间', '球团有个空位。现在签一位能马上上场的自由球员，还是保留空间先培养队里的年轻人？',
         [('先补上场空位，我想把最近几场安排好', 'management_status_review'), ('先培养新人，想让他在这队里一路成长', 'g')], 'FRANCHISE FAQ'),
        ('老将退役后的筛选', '赛季结束，一位常用投手退役了。你从自由球员里找同类型的，还是挑一种没用过的投手？',
         [('找同类型，把上季打顺的一套留下来', 't'), ('试新人，想看看换个类型后这一队会有什么变化', 'i')], 'FRANCHISE FAQ STATS'),
        ('状态不满或给替补一次', '开赛名单上主力状态不满。你留着他看看能不能撑住，还是给替补先发？',
         [('留主力，想让习惯的阵容再打一场', 'r'), ('先上替补，想知道他在正式比赛里是什么样', 'i')], 'LINEUP UPDATE'),
    ]),
    ('培养机会用在谁身上', '用球团的实际培养栏目和跨周经营场景。', [
        ('新人和常用人同时有机会', '培养页同时给了新人和常用球员机会。只够挑一项，你会选谁？',
         [('新人，想看他再过几季能不能站稳这支队', 'g'), ('常用球员，想这周就看到阵容哪里变了', 'f')], 'FRANCHISE FAQ'),
        ('加惯用能力或补一项短板', '球团培养页有两个想选的项目。你加主力的拿手项，还是把另一人的弱项补一点？',
         [('加惯用项，我想把这队打顺的特点保留下来', 'b'), ('补弱项，想让不同人上来时都能接得住', 'management_status_review')], 'FRANCHISE FAQ'),
        ('留着虚拟培养费', '球队的培养额度刚够用。有一项能做，你现在用掉，还是等后面出现想长期留的人？',
         [('现在用，我想先看改过以后有没有差别', 'creative_edit_trial'), ('先留下，想等到真正打算一直用的人', 'g')], 'FRANCHISE FAQ'),
    ]),
    ('这场自己打到哪', '采用自定义球季的亲打、观看和模拟。', [
        ('季中亲手打或看电脑打', '自定义球季还有一场想走完。你亲自打，还是坐在屏幕前看两队电脑照着阵容打？',
         [('亲自打，想把自己排出的这队带完整一场', 't'), ('看两队，我想看看名单摆好后自然会发生什么', 'i')], 'STORE UPDATE'),
        ('看一半晚点再接或模拟', '正看两支电脑队打球，时间不够了。你留到下次接着看，还是现在模拟完看结果？',
         [('晚点再接，想看到这场是怎样收尾的', 's'), ('模拟完，想先知道这场对积分表有什么影响', 'management_status_review')], 'UPDATE STATS'),
        ('好友来本地合作或各打一队', '朋友坐到旁边，今晚够打一场。你们进球团一起打电脑，还是各带一队打一场表演赛？',
         [('一起打电脑，想试试两个人怎么分着玩', 'b'), ('各带一队，换成两边都有熟人的一场', 'o')], 'STORE FAQ'),
    ]),
    ('Ego 调整到哪一项', '明确定义整体或四分项难度，并区分专项练习。', [
        ('守备难时调哪格', '打击已经顺，守备总看不过来。你只调低守备 Ego，还是把整场难度先降一档？',
         [('只改守备，想保留已经练顺的打击节奏', 'creative_edit_trial'), ('整场降一档，想先打一场轻松完整的比赛', 'pace_flexible')], 'EGO'),
        ('保留旧档或分开改投球', '开始表演赛前，你沿用上一场的统一 Ego，还是改成分项、只动投球那栏？',
         [('统一沿用，想跟上一场遇到的情况直接比', 'game_recording'), ('只改投球，看看其它部分不动时会怎样', 'creative_edit_trial')], 'EGO STORE'),
        ('计分前不限局数地练', '只够在 Practice 练一会儿。你连续打击，还是换到一直投球的那边？',
         [('连续打击，想找到自己看准球时的感觉', 't'), ('练投球，想看几次瞄准提示怎么出现', 'navigation_information_review')], 'PRACTICE UPDATE'),
    ]),
    ('球队形象先动哪件', '从三代队徽、比制服、球员列表真实项目下手。', [
        ('先改队标还是配客场制服', '自建队只剩一点时间。你先完成队徽，还是先把客场制服配出来？',
         [('完成队徽，想让队伍一眼就认得出来', 'a'), ('配客场服，想看全队穿起来是哪种感觉', 'creative_edit_trial')], 'DESIGN ART'),
        ('虚构球员外观和名字', '一位自建队新人已经放进名单。你先给他配一个认得出的外形，还是先定他在球队里的名字？',
         [('配外形，想在比赛镜头里也能一眼看见他', 'a'), ('先起名字，想让他跟队里其他角色有自己的位置', 'r')], 'DESIGN ART'),
        ('新队在哪个现成主场起步', '自建队要定主场。你选已经打熟的 Apple Field，还是换到平时不常选的 Bingata Bowl？',
         [('用 Apple Field，喜欢老球场和自己球队搭在一起', 'r'), ('换 Bingata Bowl，想试试新队配新环境是什么样', 'i')], 'PARKS ART'),
    ]),
    ('球场和灯光怎么挑', '只选三代已存在的场与条件。', [
        ('Sakura Hills 白天或夜里', '今晚表演赛定了 Sakura Hills。你用白天的那版，还是切到夜场开灯？',
         [('白天，想把球场周围的景色看清', 'a'), ('夜场，想让这局和白天看过的感觉不一样', 'i')], 'PARKS STORE'),
        ('Red Rock Park 和 Shaka', '只够打一场，你想选 Red Rock Park，还是换去 Shaka Sports Turf？',
         [('去 Red Rock Park，想重看红岩球场的颜色', 'a'), ('去 Shaka，想把这场留给平时少去的地方', 'w')], 'PARKS STORE'),
        ('两队留球场或换 Motor Yard', '同两支队再打一场。你留在刚熟悉的球场，还是换到 Motor Yard 看新的背景？',
         [('留在这儿，想跟刚那场的节奏直接比较', 'game_recording'), ('换到 Motor Yard，想看同一阵容放进去是什么样', 'a')], 'PARKS STORE'),
    ]),
    ('新赛季前先翻哪份记录', '以历史签表、各季球员统计和全队统计为准。', [
        ('去年季后赛或球员生涯表', '新赛季开球前只够翻一页。你先看去年的季后赛对阵，还是看老队员的生涯表？',
         [('看对阵，想从去年那几场比赛记回整条路', 'game_recording'), ('看老队员，想知道他在这队一路打成什么样', 'r')], 'STATS'),
        ('单季全垒打或生涯三振', '打开历史榜，你先看联赛上一季的全垒打记录，还是翻整个球团存档的三振榜？',
         [('翻全垒打，想找刚打完这季几个常见的名字', 'game_recording'), ('翻历史三振，想看看好多年合起来是谁留下来', 'c')], 'STATS UPDATE'),
        ('留住最近阵容或比较过去排名', '打完球团最后一场。下一步你先看上季和本季的积分差别，还是回首发页看看这队还想怎么排？',
         [('先比积分，我想找出两个赛季哪里很不一样', 'management_status_review'), ('先看首发，我想给下赛季留一个阵容思路', 'b')], 'STATS UPDATE'),
    ]),
    ('哪段球员变化更记得', '回顾人物成长，避免把胜负、统计直接当性格。', [
        ('新人站稳还是老将最后一季', '玩过几季球团，最先想起的是一位新人终于站稳，还是跟老将打完他的最后一季？',
         [('新人，记得之前还总犹豫要不要让他先发', 'g'), ('老将，想得起好多场他都在同一个位置', 'r')], 'FRANCHISE LINEUP'),
        ('赛季数据还是状态牌', '想起常用球员，你先想到生涯表上几季的数据，还是某一场打完以后变了的状态？',
         [('生涯表，看过去几季就会想起我做过的那些安排', 'game_recording'), ('状态栏，一眼看见变化时才真觉得这人是球队一员', 'r')], 'STATS LINEUP'),
        ('不同特性的同一场', '回想球团一场比赛，你记得先发临时换人后那场怎么走完，还是第一次看到替补的特性在屏幕亮起？',
         [('临时换人，想得起临场排出的阵容后来怎样', 'b'), ('替补特性，原来很少上场的人也能有这种时刻', 'i')], 'EA UPDATE LINEUP'),
    ]),
    ('同一块场地你记得什么', '球场的实际风格、既有灯光与整队画面。', [
        ('球衣或场外风景', '只留一张自建队截图，你选全队第一次穿齐配好的球衣，还是主场外的整片背景？',
         [('留全队，喜欢终于看到自己配的东西同框', 'creative_edit_trial'), ('留主场，第一次看到那片背景我就认得是哪一局', 'a')], 'ART PARKS'),
        ('Apple Field 和 Sakura Hills', '不看比分，你更容易想起 Apple Field 的城市背景，还是 Sakura Hills 的画面？',
         [('Apple Field，我会想起当时球飞出去和楼在一起的画面', 'a'), ('Sakura Hills，记得切过去时像换了个时代的球场', 'i')], 'PARKS ART'),
        ('草地或夜灯', '一场普通表演赛最让你记得的是白天场上颜色，还是球场灯亮起后的气氛？',
         [('白天，能记住球衣和草地上都是什么颜色', 'a'), ('夜灯，那场好像独立成一段记忆', 'r')], 'EA STORE'),
    ]),
    ('何时觉得开始会玩了', '以真实练习、难度和电脑对局反馈回忆。', [
        ('分项 Ego 或第一次打完整场', '对你来说，这作突然变顺的时候，是能按项目调好 Ego，还是第一次照原设定打完一场？',
         [('调好 Ego，少了一处卡手，别的部分照样能接上', 'creative_edit_trial'), ('打完那场，第一次能从开局顺到结算', 't')], 'EGO STORE'),
        ('一直投球和轮换整场', '更记得 Practice 里反复投到顺手的那次，还是后来在一场正式球季里换上后援的那局？',
         [('练习，记得同个提示渐渐能跟得上', 't'), ('换后援，喜欢局势一变我能重新安排名单', 'b')], 'FAQ PRACTICE'),
        ('表演赛适合回味的时刻', '旧比赛里，你更容易记住一小段打击终于练顺，还是在低 Ego 打完后一行一行翻结算？',
         [('打击练顺，想得起那个瞬间和以前有什么不同', 't'), ('翻结算，我喜欢知道自己这次留下了什么', 'game_recording')], 'PRACTICE EGO STATS'),
    ]),
    ('最像你在玩的那座球队', '留下管理、一起玩的记忆或真实成绩。', [
        ('历年签表和球团最终名单', '给这份球团留一张图，你选第一次打进季后赛的签表，还是几季后逐渐换出来的名单？',
         [('季后赛签表，记得这一站是怎么一路走过去的', 'game_recording'), ('后来名单，喜欢队里每个人都带着自己的经历', 'r')], 'STATS FRANCHISE'),
        ('陪朋友一起接档或同一场对阵', '跟朋友本地玩久了，你最想讲的是你们一起接过几次球团，还是各选一队比分追得很紧的一场？',
         [('接球团，喜欢后来还有一队人能一起照看', 'b'), ('那一场，最记得两个人都在等最后结果', 'o')], 'STORE FAQ'),
        ('球场命名线索和队徽', '你在三代给自己的队找过现成主场。后来是先记起比赛里的那个地方，还是你配出的队徽？',
         [('先记得球场，看到场边的背景就想起这队打过很多场', 'w'), ('先记得队徽，那个图形一出现我就认得是自己建的队', 'a')], 'ART DESIGN PARKS'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SMB3PC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SMB3_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=opt, signal=SIGNALS.get(sig, sig))
                     for i, (opt, sig) in enumerate(options)],
            design_purpose=purpose,
            interpretation_boundary='按本人在 Steam PC Super Mega Baseball 3 里玩过的本地模式回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id='supermegabaseball3pc', title='Super Mega Baseball 3（棒球模拟）', game_ids=['steam-988910'],
    scope='Steam Windows 三代离线球团、球季、练习、表演赛、本地合作及自定义。',
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        '中文商店保留官方英文名；目录快照有 92 条简中评价。搜索可识别 SMB3 及官方完整名称，页面加“棒球模拟”。',
        '练习和历史成绩属于三代更新 6 已上线内容。只写虚构球团、本地选择、Ego 和球场，不混续作的 Shuffle Draft、真人明星或实时在线。',
        '每次 12 个专属位置各有两道人写替代题，4 道通用，最多 2 道补问。',
    ],
    modes=[dict(id='default', label='Super Mega Baseball 3 · Steam PC 本体', initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
