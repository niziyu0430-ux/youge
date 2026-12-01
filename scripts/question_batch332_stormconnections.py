"""Original questionnaire for the standalone Steam PC Storm Connections."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/1020790/NARUTO_X_BORUTO_Ultimate_Ninja_STORM_CONNECTIONS/?l=schinese'
FEATURES = 'https://www.bandainamcoent.com/news/naruto-x-boruto-ultimate-ninja-storm-connections-roster-new-features'
TIP = ('https://en.bandainamcoent.eu/naruto/news/'
       '5-tips-you-should-know-playing-naruto-x-boruto-ultimate-ninja-storm-connections')


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'STORMCN_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam 简中本体 · 火影忍者 终极风暴羁绊', STEAM,
           'CyberConnect2 与 Bandai Namco 的独立 Windows 游戏，2023 年 11 月发售；简中界面字幕，支持日、英、法等配音。',
           'Connections 对应 Steam 1020790；不引用《终极风暴4》、博人之路或联动曲包的素材。', 'official_store'),
    source('HIST', '万代南梦宫官方 · 历史模式时间线', FEATURES,
           '历史模式把鸣人和佐助的故事重新剪在一起，从少年、中忍考试，到第四次忍界大战及最终对决，配有动画叙事和可玩对局。',
           '只问模式已收录的剧情和关卡；不把电视动画里的每场戏都认作可玩关。', 'official_product'),
    source('ACH', 'Steam 正式成就 · 两套剧情的章节、任务与评价', 'https://steamcommunity.com/achievements/1020790',
           '历史章节含下忍修行、五影会谈、第四次忍界大战两章和最终决战；两套故事均可追求 S 评价，特别故事另有任务。',
           '章节翻译以实际简中界面为准；不要求答题者背评分条件。', 'official_store'),
    source('CHAPTERS', '羁绊版实际游玩记录 · 单段重玩',
           'https://gamersantai.com/review-naruto-x-boruto-ultimate-ninja-storm-connections-pengalaman-serba-lengkap-untuk-peminat-naruto/',
           '亲历记录显示历史选单区分剧情片段和对局，章节通关后可独立重选已看过或打过的片段。',
           '仅采用原版共享关卡选择；可得的章节评分同时核对 Steam 成就。', 'firsthand'),
    source('SPECIAL', '万代南梦宫官方 · 博人与无名的特别故事',
           'https://en.bandainamcoent.eu/naruto/news/get-glimpse-of-the-exclusive-original-story-created-naruto-x-boruto-ultimate-ninja',
           '博人在故事内游戏里遇见向导无名；两人的关系逐渐改变，Merz 同第五次忍界大战的危机有关。',
           'Ninja Heroes 是故事里的游戏；特别故事是羁绊本体内容，无真实联网或另装游戏前提。', 'official_product'),
    source('NANASHI', '火影官方网站 · 无名的身份与免费实装', 'https://naruto-official.com/en/news/01_2664',
           '特别故事有无名与宇智波一族、组织零和博人的剧情；2026-08-20 她在免费更新中成为可选角色。',
           '故事初版可体验角色，选角要求正式免费更新；以本人看过主线为前提。', 'official_product'),
    source('UPDATE', '万代南梦宫 Steam v1.71 · 无名装束和语音',
           'https://www.bandainamcoent.com/news/naruto-x-boruto-ultimate-ninja-storm-connections-patch-notes-version-1-71',
           '2026-09-30 已发布 Steam v1.71；补丁确认无名“游戏向导”和“战国时代”造型对应的服装，以及宇智波光语音和特别对话。',
           '服装、语音等以当事玩家满足特别故事解锁并能看到为前提；题面用含义避免把中文简称当成界面逐字名。'),
    source('OFFLINE', '万代南梦宫官方 · 自由对战五种入口', FEATURES,
           '本地自由对战可单场 1P/2P、练习、连打生存、最多 8 人或 AI 的锦标赛与最多 4 人或 AI 的联赛。',
           '参加数是模式配置人数，未称需要同一时刻连接 8 个控制器。', 'official_product'),
    source('CONTROLS', '万代南梦宫官方 · 简单操作与普通操作', TIP,
           '可以选择简单或普通操作，简单操作让部分游戏忍术组合更容易发出。',
           '只问手柄或键盘游戏操作的选择；不要求具体输入顺序、伤害值或实际动作。', 'official_product'),
    source('TEAMS', '万代南梦宫官方 · 单人、援护与联手奥义', TIP,
           '可选一、二或三位忍者，有援护和不同组合；博人、鸣人、雏田有特定联手演出。',
           '队伍和奥义全是软件内虚构规则；不用进阶 DLC 形态或精确技术攻略。', 'official_product'),
    source('SEVEN', '游戏实录 · 少年第七班组合动画', 'https://www.youtube.com/watch?v=sKc5MQkevBg',
           '0:17 可见少年鸣人、佐助、小樱组成第七班时的本体联手动画。',
           '只用这个时间点的本体三人组合；同片内 DLC、外语活动和其它组合均不设为必需。', 'firsthand'),
    source('STYLE', '万代南梦宫正式玩法 · 装扮、收藏和结束画面', FEATURES,
           '完成游戏对局可得外观：服装、配件、角色姿势、印章、首页背景等。',
           '只问本体已到手的小物件；不依赖收费皮肤、音源包或赛季。', 'official_product'),
    source('FINISH', '万代南梦宫正式发售说明 · 角色自订',
           'https://www.bandainamcoent.com/pt_br/news/legendary-ninjas-reunite-from-the-naruto-franchise-available-now-on-consoles-and-pc',
           '确认 PC Steam 正式版，支持角色配件、Finish Scenes 等自定义外观。',
           '游戏结束画面用于收藏题；不使用另购的动画歌。', 'publisher_press'),
]


GROUPS = [
    ('在历史模式先回看哪一段', '用实际章节选择还原玩家想怎样补一段历史。', [
        ('中忍考试还是五影会谈', '中忍考试和五影会谈都玩过了。回历史模式重开一段，你想先看哪个？',
         [('中忍考试，想看看鸣人那时和同辈怎么相处', 's'), ('五影会谈，想弄清几边的立场怎么碰在一起', 'a')], 'HIST ACH CHAPTERS'),
        ('把战争上下两章接起来', '第四次忍界大战前后两章都开了。你是重看前一章，还是接着打后一章？',
         [('重看前一章，有些事我想接上再往下玩', 'navigation_information_review'), ('先开后一章，想知道大战的后半段怎么收', 'i')], 'HIST ACH CHAPTERS'),
        ('决战前的回顾', '历史模式最后一章已经打过。准备重开时，你先回最早的章节，还是再打决战？',
         [('回少年篇，想看看两个人刚认识时的样子', 'a'), ('再打最后一章，想把上一次没打顺的地方过好', 't')], 'HIST ACH CHAPTERS'),
    ]),
    ('在特别故事的已开放段落找自己关心的东西', '以博人和无名的本体剧情作为行动入口。', [
        ('在游戏里初见无名', '博人在游戏里初见无名那一幕已经看过。回到特别故事，你想重看开头，还是接着往下？',
         [('重看，想留意当时两个人怎么开始相信对方', 'a'), ('往下，想知道忍界的不对劲从哪里开始', 'i')], 'SPECIAL NANASHI'),
        ('无名身份或鸣人佐助重逢', '特别故事里已看到无名身份，也看过鸣人和佐助再对上。只有时间重看一段，你选哪段？',
         [('看无名，想听她怎么理解自己遇到的事', 'a'), ('看鸣人和佐助，想弄清他们这一回为什么对上', 'navigation_information_review')], 'SPECIAL NANASHI'),
        ('无名后来加入可选角色', '更新后无名已经能选。现在是去自由练习试她，还是回特别故事重看向导那一幕？',
         [('先试角色，想看看自己上手时是什么样', 'i'), ('先重看故事，想起她怎样跟博人搭上话了', 'a')], 'NANASHI SPECIAL OFFLINE'),
    ]),
    ('成绩出来后是补目标还是继续玩', '围绕两个模式实际采用的关卡、任务和可见 S 评价。', [
        ('历史章节没拿 S', '历史章节过了但还没到 S。下次你会在哪儿开始？',
         [('重开刚才这一段，想把知道没做好的地方补上', 't'), ('照着时间线往下一章走，想先把故事看全', 'a')], 'ACH CHAPTERS'),
        ('特别故事任务还空一格', '特别故事的一项任务还没完成，主剧情也能往前了。你先做什么？',
         [('留在任务那儿，试着把漏的一项勾上', 'f'), ('先往故事走，下回有空再一起补任务', 'pace_flexible')], 'ACH SPECIAL'),
        ('剧情片段或同章实战', '历史菜单里有已经看过的剧情片段，也有同章的对局。你想从哪儿重开？',
         [('开剧情，想再听一次角色在上场前说了什么', 'a'), ('开对局，只想把这关的评价再打高一点', 't')], 'CHAPTERS ACH'),
    ]),
    ('选一种顺手的游戏操作', '用本体简单与普通操作和实际练习选项观察个人选择。', [
        ('第一次试玩两种操作', '第一次用手柄玩《羁绊》，你会用简单操作，还是直接用普通操作？',
         [('简单操作，先看懂画面里角色在做什么', 'pace_flexible'), ('普通操作，想从一开始就熟悉自己的输入', 't')], 'CONTROLS STEAM'),
        ('换角色需要重新练', '换到常用阵容里没练过的佐助。你先用哪种操作试他？',
         [('简单操作，先试出和自己熟角色的节奏差在哪', 'i'), ('普通操作，想照日常打法把他的招式弄顺', 'p')], 'CONTROLS TEAMS'),
        ('按起来不稳时怎么找原因', '同一段忍术组合老按不出来。下一轮，你先改简单操作，还是在练习里继续试原设置？',
         [('试简单操作，先看看完整动作长什么样', 'creative_edit_trial'), ('保留原设置，在练习里把按不顺的那段拆开试', 't')], 'CONTROLS OFFLINE'),
    ]),
    ('自由对战怎么排队伍', '用正式的单人、多人援护、联手演出产生取舍。', [
        ('少年期第七班', '自由对战能选少年鸣人、佐助和小樱。你上第七班，还是留个位置给别的忍者？',
         [('上完整第七班，想在游戏里看到他们联手的画面', 'a'), ('换一个人，想看看新援护怎么配', 'i')], 'TEAMS SEVEN OFFLINE'),
        ('博人和家人组队', '选了博人，鸣人和雏田也都能上。你是凑一家人的联手，还是沿用平常的队伍？',
         [('凑这一家，我还想看看三人同场是什么样', 'a'), ('用平常那队，今晚想把已经熟悉的配合玩顺', 'p')], 'TEAMS'),
        ('练一个角色或带援护', '练习房只想把一个人的动作熟一点。你打算带援护，还是单选这一个人？',
         [('带上平时那一位，想连带看看两个人怎么接', 't'), ('只选一人，想先摸清他本身的手感', 'navigation_information_review')], 'TEAMS OFFLINE'),
    ]),
    ('自由对战一局局怎么开', '针对正式离线项目安排玩家能接受的节奏。', [
        ('本地联赛或锦标赛', '几位朋友一起玩，联赛和锦标赛都能开。你想先选哪种？',
         [('联赛，想和不同的人都打一场', 's'), ('锦标赛，想从头看一条对阵表怎么走到最后', 'f')], 'OFFLINE'),
        ('生存或一场短对局', '今天只想和电脑玩。你想去生存模式连打，还是自由对战开一局就收？',
         [('生存，想看看这次能连续走多远', 't'), ('打一局，想自己挑个对手轻松过过招', 'pace_flexible')], 'OFFLINE'),
        ('先让朋友试手还是先开赛', '朋友还没用过简单操作。准备本地打比赛时，你会先做什么？',
         [('给他留一轮练习，熟悉角色后一起开赛', 'c'), ('直接从单场对战开始，每打一局就换点设置试', 'r')], 'OFFLINE CONTROLS'),
    ]),
    ('开打前先改哪一种外观', '以实际装扮选项和已开放的素材表达玩家的视觉选择。', [
        ('服装还是配件', '给常玩的角色装扮，已有新衣服，也有新配件。你先动哪块？',
         [('先换服装，想看看角色整体换个样是什么感觉', 'creative_edit_trial'), ('先换配件，想保留原来喜欢的衣服', 'p')], 'STYLE FINISH'),
        ('先选角色姿势或首页背景', '刚拿到角色姿势和一个首页背景。回菜单后你先换哪样？',
         [('换角色姿势，想让这个人看起来更像我记得的样子', 'a'), ('换首页背景，想让打开游戏先看到喜欢的画面', 'creative_edit_trial')], 'STYLE'),
        ('无名已开放的两种造型', '无名的向导和战国造型都开了。自由对战里你先想用哪套？',
         [('向导造型，第一次遇到无名就是那个样子', 'a'), ('战国造型，想看看回到她自己的年代会是什么感觉', 'i')], 'UPDATE NANASHI'),
    ]),
    ('选先看还是先听的内容', '通过本体语音、结束画面和已解锁奖励看个人取舍。', [
        ('日语与英语', '重新加载博人遇见无名那一段。你想保留熟悉的配音，还是换一套听听？',
         [('保留原来的配音，熟悉的语气容易让我接回故事', 'p'), ('换日语或英语对照，想听听他们怎样说同一句话', 'i')], 'STEAM SPECIAL'),
        ('角色印章或结束画面', '手里有新的结束画面，也有角色印章。你准备先看看哪个？',
         [('看结束画面，想知道打完一局会呈现什么样', 'a'), ('看角色印章，想找一个和朋友玩时想用的', 's')], 'STYLE FINISH'),
        ('在特别故事奖励里挑一项', '更新后无名的衣服和宇智波光的语音都已经解锁。你先去哪边看？',
         [('去看衣服，想对照故事里两个时期的样子', 'creative_edit_trial'), ('去看语音，想听和之前印象不一样的台词', 'a')], 'UPDATE NANASHI'),
    ]),
    ('回忆两代主角的故事', '以自己已经经历的本体故事画面回顾。', [
        ('少年鸣人和后来决战', '鸣人还是下忍时的一幕，和他后来与佐助的决战，哪件让你更想回历史模式？',
         [('下忍时的事，想起了两个人一路怎么慢慢变', 'a'), ('决战，比较想再亲手把最后那一场打完', 't')], 'HIST ACH'),
        ('博人与无名相识或揭开身份', '特别故事里，最先让你在意无名的是她刚遇见博人，还是后来弄清她的身份？',
         [('刚遇见的时候，喜欢他们相处逐渐变得自然', 's'), ('弄清身份的时候，终于看懂开头她为什么那样说', 'navigation_information_review')], 'SPECIAL NANASHI'),
        ('两代故事在角色上留下的印象', '两套故事都玩过。你想让别人先知道鸣人和佐助的旧故事，还是博人和无名的新故事？',
         [('讲鸣人和佐助，想从他们最早认识的地方讲起', 'a'), ('讲博人和无名，想把这版才有的新故事说给他听', 'i')], 'HIST SPECIAL'),
    ]),
    ('回忆练过的角色与阵容', '用既有组合、评价和游戏操作重新描述一次成功体验。', [
        ('第七班演出或一人上场', '你玩过全第七班联手，也用同一个角色单打过。哪个还会让你想再按一次开始？',
         [('第七班，喜欢那段画面把三个人凑回一起', 'a'), ('单打，想把熟角色的手感一直保持下去', 't')], 'TEAMS SEVEN'),
        ('操作顺手或章节评价', '学会简单操作和第一次给历史章节打出 S，你更记得哪次？',
         [('简单操作，终于可以把注意力放在屏幕上了', 'pace_flexible'), ('S 评价，记得自己把哪一段反复试顺了', 't')], 'ACH CONTROLS'),
        ('自由练习无名还是看她原来的剧情', '更新后用过无名，也看过她早先的特别故事。你更愿意再体验哪段？',
         [('自由练习，想知道这位新可选角色有哪些手感', 'i'), ('特别故事，想再看她和博人怎样把话说开', 'a')], 'NANASHI OFFLINE'),
    ]),
    ('回顾和朋友玩过的离线方式', '以模式的显示、退出节奏和实际小队体验回顾。', [
        ('联赛循环或锦标赛决赛', '你和朋友玩过联赛，也玩到过锦标赛最后一场。哪种经历想再来一次？',
         [('联赛，想和每个人都过过招，聊聊各自的角色', 's'), ('锦标赛，喜欢看到这几局最后收成一场决赛', 'f')], 'OFFLINE'),
        ('对战或轮流打生存', '你们同屏打过，也轮流接过手柄续打生存。哪种玩法更像你乐意约朋友来做的？',
         [('同屏，和朋友选不同的忍者打一局最直接', 'r'), ('轮流生存，想看对方会把刚才那局续成什么样', 's')], 'OFFLINE'),
        ('没人教时与朋友在时的入门', '你独自用练习模式试过角色，也在本地跟朋友练过。哪种更帮你玩下去？',
         [('自己练，可以慢慢试还不顺手的地方', 't'), ('跟朋友玩，边玩边问更容易知道自己卡在哪', 's')], 'OFFLINE CONTROLS'),
    ]),
    ('回顾留在菜单里的游戏记忆', '通过已获得的自定义素材、故事配音和结尾回顾兴趣。', [
        ('穿搭或收齐已能取出的奖励', '已经配过喜欢的忍者装扮，也补过特别故事任务。哪件事更让你愿意回游戏？',
         [('配装扮，想看看同一个角色还会有什么样子', 'creative_edit_trial'), ('补任务，想把故事名单里没做到的那几项做完', 'f')], 'STYLE ACH'),
        ('语音记忆或画面记忆', '重看过鸣人和佐助的最后一场。最容易想起来的是一句对白，还是那场的画面？',
         [('对白，记得其中一人的语气是怎样变的', 'a'), ('画面，一想到那段我就想再回历史模式看一眼', 'game_recording')], 'HIST CHAPTERS STEAM'),
        ('想到无名的新服装或博人的新故事', '现在想起无名，先记得现在可选的战国造型，还是当时博人在游戏里遇到的向导？',
         [('战国造型，衣服和当年看到的形象很不一样', 'creative_edit_trial'), ('向导，那段后来想起来还是跟博人的关系有关', 'a')], 'NANASHI SPECIAL UPDATE'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'STORMCNPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'STORMCN_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在 Steam Windows 羁绊版看过的剧情与实际开放的角色和菜单回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='narutoborutostormconnectionspc', title='NARUTO X BORUTO 火影忍者 终极风暴羁绊',
              game_ids=['steam-1020790'],
              scope='CyberConnect2 原生 Steam Windows 独立本体，含历史、特别故事、离线对局、训练、角色和菜单。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['为羁绊独立本体题包，简中正式标题对应 Steam 1020790。',
                               '无名是首发故事角色，后由 2026 免费 1.70 成为可玩角色；1.71 修复达到剧情条件的服装和语音发放。',
                               '离线功能为主，题面只用已见剧情和虚构规则；装扮以已可选为前提，标准版即可作答。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='火影忍者 终极风暴羁绊 · Steam PC', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
