"""Original NBA 2K27 questions for the Windows Steam standard edition."""

from question_authoring import SIGNALS


NEWS = 'https://store.steampowered.com/news/posts/?enddate=1787076161&feed=steam_community_announcements'


def source(key, title, url, fact, limit, kind='official_support'):
    return dict(id=f'NBA27_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 简中 Windows 正式版',
           'https://store.steampowered.com/app/4356430/NBA_2K27/?l=schinese',
           'Windows 标准本体有简中界面，商店列 MyCAREER（辉煌生涯）、MyNBA（篮球联盟）和本地对阵。',
           '只引用 Steam 本体，不用额外版或移动版。', 'official_store'),
    source('LAUNCH', '2K 正式发售公告',
           'https://newsroom.2k.com/news/ball-over-everything-in-nbar-2k27-now-available',
           '2K 公告 2026-09-04 全球发售，Steam 换日显示 09-03；MyCAREER Eras、MyNBA Legacy、The W 已发布。',
           '不使用预先公布但未证实发售的计划。', 'developer'),
    source('MODES', '2K 2K27 模式表',
           'https://support.nba2k.com/hc/en-us/articles/54276003253907-NBA-2K27-Game-Mode-Breakdown',
           '2K27 有全新 GM 信任、MyNBA Legacy、球员创建预览、分年代生涯和新故事。',
           '题面避开 MyTEAM、抽取、付费和社区分享。'),
    source('FRONT', '2K MyNBA 正式报道 · 合同、信任和资产',
           'https://newsroom.2k.com/news/nbar-2k27-mynba-answers-the-community-with-a-back-to-basics-franchise-overhaul-and-modern-cba-rules',
           'MyNBA 新加 GM Trust、改自由市场和阵容管理、支持 100 年长期档。',
           '只使用游戏菜单决策，不涉及真实球员合同、商业建议。', 'developer'),
    source('DETAIL', 'Visual Concepts 对应 Steam 报道 · 经理信任与自由市场界面', NEWS,
           '自由市场有按位置查看的深度表、每日简报；给现有球员续约及完成老板任务可提高信任，违约可让信任降低。',
           '只写虚构存档里的前台界面和已有选项。', 'developer'),
    source('HISTORY', 'Visual Concepts · MyNBA 历史玩法和选秀清单', NEWS,
           'MyNBA 增 75 个复古球场、历史变更开关、选秀顺序列表可顺排、重复、乱序或倒序；季后赛主客赛程可设置。',
           '不把 MyNBA 自订功能搬到历史锁定的 MyCAREER Eras。', 'developer'),
    source('LEGACY', 'Visual Concepts · MyNBA Legacy 传奇档细节', NEWS,
           '现代档可把所选球员还原新秀或保留现状，场上锁定此人；可实际打或模拟达成统计里程碑，进度中可换徽章或参加训练营。',
           '只用游戏中独立的本地模式和已开放的游戏进度选择。', 'developer'),
    source('W', '2K 明确 The W 与 MyWNBA 两类单人体验',
           'https://newsroom.2k.com/news/nbar-2k27-mywnba-and-the-w-put-players-in-control-in-the-front-office-and-on-the-court',
           'The W 支持生涯属性重新分配、球队与队友徽章，战术逐渐随教练信任解锁；MyWNBA 可经营球队并调模拟。',
           '不把球员生涯和球队经营页面混用。', 'developer'),
    source('WBADGE', 'Visual Concepts · The W 徽章具体选择与球队面板', NEWS,
           '可加深一位队友上的增益，或让所选徽章覆盖更多队友；完成目标解锁球队徽章槽。',
           '只涉及虚拟技能页和当事人已解锁菜单。', 'developer'),
    source('CAREER', '2K · 辉煌生涯 Eras、Fire & Concrete 和选秀',
           'https://newsroom.2k.com/news/nbar-2k27-mycareer-adds-five-playable-eras-an-expansive-new-story-and-first-ever-co-op-play',
           '五个历史起点有旧比分样式、球员名单及目标；现代线经高中、G League、Rucker Park，有选秀或手动选队，Trace 可以由 AI 控制。',
           '只在已经可用的 2K 线上生涯或过去经历中理解，不承诺离线。', 'developer'),
    source('OCT', '2K 十月正式补丁及已实装 25 年历史线',
           'https://newsroom.2k.com/news/nbar-2k27-season-2-celebrates-nba-tip-off',
           'Patch 2.0 已实装 MyCAREER Eras 可连续体验跨年代 25 年；此为客户端功能并非赛季奖励。',
           '不混配 MyNBA 的 100 年上限和当季限时内容。', 'developer'),
    source('ONLINE', '2K 当前在线服务表',
           'https://support.2k.com/hc/en-us/articles/33058906107667-2K-Online-Services-Status',
           '计划 2028-12-31 结束 NBA 2K27 在线服务；官方列 Play Now、MyNBA、MyGM、Learn 2K、MyWNBA 和 The W 可离线。',
           '首次 PC Steam 验证另算，不用 MyCAREER 作为离线或默认答题条件。'),
    source('PC', '2K Windows Steam 初次运行与 PC 版本支持',
           'https://support.nba2k.com/hc/en-us/articles/53431155087891-NBA-2K27-PC-System-Requirements-and-Troubleshooting',
           'Windows Steam 是正式新一代本体，首次安装要求在线验证。',
           '不混用 Xbox 应用迁移、Apple Arcade 或旧主机接口。'),
]


GROUPS = [
    ('自由市场页先看什么', '从 2K27 确证新增的球队自由市场菜单选择次序。', [
        ('按位置深度表和每日简报', 'MyNBA 的冻结期刚开。你先查各位置还剩谁，还是先看当天签约简报？',
         [('查位置，想看看哪里真正缺人', 'navigation_information_review'), ('看简报，想知道其它队今天先做了什么', 'management_status_review')], 'DETAIL FRONT'),
        ('续约与接触外部球员', '你这队有个老队员能谈续约，外面也有一名想签的球员。先处理哪边？',
         [('先谈队里的，想把熟悉的阵容多留一年', 's'), ('先谈外面的，想看看这个位置能变成什么样', 'i')], 'DETAIL FRONT'),
        ('每日简报与休赛期总结', '自由市场这几天一直在更新。你想每天翻一次新签约，还是等休赛期总结出来再对照？',
         [('每天翻，怕错过队伍变化是从哪天开始的', 'navigation_information_review'), ('等总结，想一次看明白到最后变了什么', 'f')], 'DETAIL FRONT'),
    ]),
    ('新信任条下一步做什么', '用游戏的球队信任、情绪和界面反馈作决定。', [
        ('MyGM 的老板任务和球队续约', 'MyGM 的老板任务和一个到期续约同时在手。今晚只能专心看一件，先处理哪个？',
         [('做老板任务，想把已经收到的事项推进完', 'f'), ('先做续约，想把球队里熟悉的联系留住', 's')], 'DETAIL FRONT'),
        ('谈判页面上的承诺', '一个自由球员要你在存档里保留他的老队友。你会接下承诺留这对搭档，还是去看不附这个条件的人？',
         [('留搭档，想让这两人长期同队', 's'), ('看别人，想给阵容保留更多调动余地', 'y')], 'DETAIL FRONT'),
        ('双人搭档已经显示在球队页', 'MyNBA 已出现动态搭档提示。你先看两个人一起上场的表现，还是先翻全队情绪和名单？',
         [('看搭档表现，想知道画面里能不能看出配合', 't'), ('先翻全队，想看看留这两人对其它人怎样', 'management_status_review')], 'DETAIL FRONT'),
    ]),
    ('历史存档怎么开始变化', '在 MyNBA 本地 Eras 中使用已确认的历史和联赛定义。', [
        ('留历史的队标变化或关掉', 'MyNBA 历史档还没正式开始。你会留着扩队和改队标的历史变化，还是先关掉看看固定联盟？',
         [('留着，想看到队伍按年代慢慢变样', 'a'), ('关掉，想在同一份联赛结构下做自己的安排', 'creative_edit_trial')], 'HISTORY FRONT'),
        ('两批选秀清单的顺序', '历史选秀列表已经排好。你会按年代顺序来，还是打开倒序看看谁会先出现？',
         [('顺排，想让几个年代接得起来', 'y'), ('倒排，想看不一样的俱乐部历史', 'creative_edit_trial')], 'HISTORY FRONT'),
        ('复古球场还是联赛规则页', '乔丹时代的 MyNBA 档刚开，你会先去看一场复古主场，还是先翻历史规则的选项？',
         [('看球场，想先看看转播画面对不对味', 'a'), ('看规则，想知道存档之后怎么变化', 'navigation_information_review')], 'HISTORY FRONT'),
    ]),
    ('传奇模式在球场还是菜单', '使用 2K27 MyNBA Legacy 专属的角色锁定、训练、模拟。', [
        ('现状或新秀版文班亚马', 'MyNBA Legacy 选了文班亚马。你会用现在的数值开档，还是回到游戏里的新秀状态慢慢打？',
         [('用现在的，想直接看看他在已有水平能做什么', 'pace_flexible'), ('从新秀开始，想看自己把生涯慢慢玩出来', 'f')], 'LEGACY LAUNCH'),
        ('亲自打一场还是模拟', '传奇档还差一点到下一个统计目标。今晚你会锁定球员亲自打一场，还是模拟几场看看会到哪？',
         [('亲自打，想让这次结果由自己参与', 't'), ('模拟几场，想快点看整个阶段的发展', 'pace_flexible')], 'LEGACY FRONT'),
        ('换徽章或开训练营', '传奇档已有可用徽章和训练营。你会先换一套已有徽章打个对照，还是去训练营培养一个属性方向？',
         [('换徽章，想看一场短比赛里能不能感觉到差别', 'creative_edit_trial'), ('开训练营，想给这名球员接下来定个方向', 'y')], 'LEGACY'),
    ]),
    ('The W 属性怎么继续', '围绕角色已有机会改变的属性与已开放战术。', [
        ('把点留原处或挪一点', 'The W 已能回收并重新分配点数。你会留住熟悉的能力，还是挪一点去试一直感兴趣的方向？',
         [('留住，想比较几场都用同一套是什么样', 't'), ('挪一点，想看看自己会不会更喜欢新方向', 'creative_edit_trial')], 'W WBADGE'),
        ('刚解锁快速战术', 'The W 里教练刚放开快速战术。你会开局就试新菜单，还是先打一场把它留到下回？',
         [('先试，想知道游戏多给了我哪些选择', 'i'), ('先照常打，今天只够走完这一场', 'pace_flexible')], 'W WBADGE'),
        ('教练目标和徽章页面', 'The W 有一个没完成的教练目标，菜单也能看新队友徽章。赛前想先弄明白哪边？',
         [('先看目标，想清楚这次试着做到什么', 'f'), ('看徽章，想看看某位队友怎么和自己配合', 's')], 'W WBADGE'),
    ]),
    ('一枚徽章先照顾谁', '围绕 The W 实装的球队、个人队友和赛季选择。', [
        ('一位队友或扩大覆盖', 'The W 的同一枚队友徽章可加深一位，也可扩到多人。你把这次用在谁身上？',
         [('留一位，想在同一组合里深入试几场', 't'), ('扩到多人，想跟不同队友试试配合', 'g')], 'W WBADGE'),
        ('球队徽章与常用队友', '你有空研究球队徽章，也能去看常用搭档的徽章。开赛前先看哪一页？',
         [('先看球队，想知道全队能有哪些新选择', 'management_status_review'), ('看搭档，最关心我和她现在怎么配合', 's')], 'W WBADGE'),
        ('场上出现 PlayVision 提示', 'The W 解锁一项战术，场上能看到新的 PlayVision 提示。你先看完整提示，还是留一场专试自己最常用的打法？',
         [('看提示，想先弄清楚新画面出现了什么', 'navigation_information_review'), ('沿用打法，想看看自己的习惯打起来怎样', 't')], 'W WBADGE'),
    ]),
    ('MyWNBA 从前台还是球场推进', '只说 WNBA 本体经营、比赛、选秀和模拟。', [
        ('年轻人选秀与当前赛果', 'MyWNBA 这个档离选秀还有几场比赛。今晚你会先看选秀人选，还是先把临近的一场亲自玩完？',
         [('先看选秀，想给下一季做安排', 'y'), ('直接打，想先把这一场做完', 'f')], 'W FRONT'),
        ('复盘赛季先写什么', 'MyWNBA 刚结束一场，球队名单和赛季进度都可以看。你会先研究名单，还是先接着推进赛季？',
         [('先看名单，想知道现在我最信任哪些人', 'management_status_review'), ('接着推进，想趁今晚看看下一场', 'f')], 'W FRONT'),
        ('前台的短合同还是保留轮换', 'MyWNBA 可谈一份十天短合同，当前轮换也还能用。你想在游戏里添一名新球员，还是留着看现有人？',
         [('试短合同，想看看这个位置换人会怎样', 'i'), ('留原轮换，想让眼前几场用同一套阵容', 'y')], 'W HISTORY DETAIL'),
    ]),
    ('只安排这一段的本体选项', '选择确认存在的比赛入口、游戏规则与长期档。', [
        ('直接比赛或老档', '现在只想玩半小时。你会从 Play Now 开一场，还是回自己的 MyNBA 档先弄一件前台事务？',
         [('开一场，今天想看看比分走到最后', 'f'), ('回 MyNBA，想把球队名单继续整理下去', 'y')], 'STORE FRONT ONLINE'),
        ('五战三胜按哪种主客顺序', '自订联赛的五战三胜系列赛，可选交替主客或 2-2-1。你会留 2-2-1，还是试一次逐场交替？',
         [('留 2-2-1，想把比分和上次的赛程放一起看', 't'), ('试交替，想看看换球馆会带来怎样的回忆', 'creative_edit_trial')], 'HISTORY FRONT'),
        ('关掉不想改的版本演进', '一个 MyNBA 档要长时间玩，规则提案菜单已开。你会先检视当前提案，还是沿用现有规则多打几场？',
         [('先检视，想把能影响这条存档的变化弄清楚', 'navigation_information_review'), ('先打几场，想看看这批人自然能走到哪', 'pace_flexible')], 'HISTORY FRONT'),
    ]),
    ('最记得经理档去了哪一步', '回顾实际球队存档中的两种不同印象。', [
        ('自由市场收尾前后', '你翻过 MyNBA 的每日简报和休赛期总结。现在更记得某天突然签下的人，还是最终阵容完整的那一刻？',
         [('某天的签约，看到名字时真没想到', 'i'), ('最终阵容，才看得出整个休赛期做了什么', 'f')], 'DETAIL FRONT'),
        ('保留搭档和一份信任变化', '有一档留下过熟悉的动态搭档，你也看见 GM 信任发生了变化。现在更想回到球场看搭档，还是翻前台看当前信任？',
         [('看搭档打球，想看看两人留在一起的样子', 's'), ('看信任，想知道这档变成了什么样', 'management_status_review')], 'DETAIL FRONT'),
        ('一份历史选秀清单的变化', '按年代和倒序清单都试过。现在想重开，更想让新秀按历史出现，还是还愿意看看先来的意外球员？',
         [('按历史，想看同一批人再一次碰在一起', 'y'), ('换顺序，那些意外才让我想继续往下玩', 'i')], 'HISTORY FRONT'),
    ]),
    ('留下传奇档的哪段', '回顾本机球员锁定和长期培养已出现的体验。', [
        ('从新秀与已成熟的开档', '你用同一位传奇分别从新秀和现状开过。更想继续的存档，是从头养的，还是一上来就打熟练回合的？',
         [('从新秀养的，记得属性是怎样一路走过来的', 'y'), ('现状档，最记得上场马上能做什么', 'a')], 'LEGACY FRONT'),
        ('模拟到里程碑与亲手完成', '一个统计里程碑你亲手打过，也看过模拟结果做到了。哪次更愿意记下来？',
         [('亲手打的，记得最后达成前怎么过那几回合', 't'), ('模拟的，想把它放回整段赛季看怎么到的', 'management_status_review')], 'LEGACY'),
        ('徽章与训练留下的是谁', '你替传奇球员试了新徽章，也开过训练营。现在重看那档，会先检查留着的徽章，还是当时长期培养的方向？',
         [('看徽章，想想哪个游戏效果后来最顺手', 't'), ('看培养方向，想知道之后是否还沿着这条路', 'y')], 'LEGACY'),
    ]),
    ('女篮档里最先想起什么', '在 The W 和 MyWNBA 的独立体验中回顾。', [
        ('The W 影响一人或整队', '球队徽章和队友徽章都开过。回想最顺的一场，更记得全队有了变化，还是和一个人多打了几次配合？',
         [('全队的变化，感觉这局跟前几场完全不同', 'g'), ('一位队友，记得为什么后来一直选她', 's')], 'W WBADGE'),
        ('MyWNBA 自己的前台与完整比赛', 'MyWNBA 里，你组过阵容也亲自玩了比赛。哪个时刻更能代表你喜欢这档的理由？',
         [('阵容终于聚齐，几次前台决定接上了', 'y'), ('第一次整场打完，终于看到这队上场会怎样', 'f')], 'W FRONT'),
        ('重新分配后愿意重来的那次', 'The W 有一阵把属性都集中在原方向，后来又挪过。最愿意再开的是已经形成习惯的那一套，还是后面试出来的？',
         [('原来那套，最能看出自己一点点熟起来', 't'), ('后来的，想看看换方向以后还有哪些选择', 'i')], 'W WBADGE'),
    ]),
    ('旧画面与剧情留下什么', '主用本体历史档，替代可回顾亲历的联网生涯。', [
        ('老球馆或自订联盟结果', 'MyNBA Eras 里，你看过复古主场，也试过改联赛规则。最想再开一次的是老场景，还是自己改完规则的那个档？',
         [('老场景，后来看到球馆就会想起那个年代', 'a'), ('自己改的存档，想知道联赛还会怎么变', 'creative_edit_trial')], 'HISTORY FRONT'),
        ('Fire & Concrete 的学校或 G League', '如果玩过联网《Fire & Concrete》，你更记得高中故事开头，还是 Trace 到 G League 加进来的那一段？',
         [('高中故事，认识主角是怎么走到这里的', 's'), ('Trace 的一段，两个人同队后故事开始变化', 'g')], 'CAREER LAUNCH'),
        ('仍会回到旧赛历还是回放残局', '在同一份 MyNBA 档，你既玩到了季后赛，也调过这轮的主客安排。现在更想重看重要一场，还是回规则页试另一种安排？',
         [('重要一场，那次打完印象最深', 'f'), ('规则页，想用同一阵容换一种经历', 'creative_edit_trial')], 'HISTORY FRONT'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'NBA27PC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        boundary = '仅回想本人曾在联网生涯玩过的剧情。' if number == 12 and index == 1 else '仅用本人 Windows 标准本体在当前存档已可见的项目。'
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'NBA27_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)],
                             design_purpose=purpose, interpretation_boundary=boundary))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='nba2k27pc', title='NBA 2K27', game_ids=['steam-4356430'],
              scope='Windows Steam 新一代正式本体，单人 MyNBA／MyGM、Legacy、The W、MyWNBA、Play Now，有限历史生涯回顾。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['全球正式日期 2026-09-04，Steam 简中支持，最初 Steam 验证需联网。单机范围按 2K 官方服务表。',
                               '特有的 2K27 选秀清单、GM 信任、Legacy 和 The W 改进已实现。仅含一道联网辉煌生涯的过去体验。',
                               '不混旧代、Apple Arcade、Nintendo Switch 2 限定内容、额外版、付费或抽取。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='NBA 2K27 · Windows 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
