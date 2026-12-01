"""Windows Steam Dawn of War III base game questionnaire."""

from question_authoring import SIGNALS, pack


PREFIX = 'DOW3285190'
MANUAL = 'https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/285190/manuals/DOW3_PC_MANUAL_EN.pdf'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
        'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', 'Relic 简中商店页',
              'https://store.steampowered.com/app/285190/Warhammer_40000_Dawn_of_War_III/?l=schinese', 'developer',
              ['Windows 本体、阿克隆、星际战士、兽人、灵族，玛卡、戈古兹和加百列·安格洛斯'], '用本作简中称呼。'),
    reference('BUILD', 'SteamDB 正式分支和 Windows 游戏内容', 'https://steamdb.info/app/285190/depots/',
              'store_build_history', ['商品 public 8003163，公开时间 2022-01-14，Windows depot 285191'],
              'App 分支标识用于确认范围，不将 2022 年各平台构建的变动视为 Windows 新增玩法。'),
    reference('MENU', 'Relic Windows 官方手册第 13–14 页', MANUAL + '#page=13', 'developer',
              ['战役、玩家档案、个人头像、历史、精英页、涂装、教程、百科、录像，资源和目标入口'],
              '只引用帮助、显示、收藏及选择界面。'),
    reference('PAINT', 'Relic Windows 官方手册第 11 页', MANUAL + '#page=11', 'developer',
              ['可用底色或自定义，造型预览，精英与学说各自的栏位'], '涂装用于主菜单与自定义、多人，战役内不支持调用。'),
    reference('XP', 'Relic Windows 官方手册第 12 页', MANUAL + '#page=12', 'developer',
              ['战役或对局中的精英经验，精英升到等级 10，成长奖励'],
              '跳过过时骷髅货币；正式版本以 2017-09-26 公告为准。'),
    reference('UPDATE', 'Relic 2017-09-26 免费更新',
              'https://store.steampowered.com/news/posts/?appids=285190&enddate=1508433260&feed=steam_community_announcements',
              'developer', ['基础精英和学说直接可用，精英成长及战役奖励仍独立，单人对 AI 入口'], '不用首发货币。'),
    reference('REWARD', 'Relic 2017-07-20 战役奖励正式说明',
              'https://store.steampowered.com/news/posts/?appids=285190&enddate=1500895301', 'developer',
              ['任务选页奖励预览；第 1、4、8、17 关给精英皮肤和同主题档案头像'],
              '列表包括改装暴风小子、戴头盔的约拿、典籍玛卡和塔尔塔罗斯加百列。'),
    reference('SAVE', 'Relic 2017-08 免费战役自动存档',
              'https://store.steampowered.com/news/posts/?appids=285190&enddate=1504029704&feed=steam_community_announcements',
              'developer', ['手动存档和进度自动存档，自定义精英涂装能沿用队色和徽章'],
              '设定题仅在该档确有两份可选存档时采用。'),
    reference('FREE', 'Relic 秋季更新和三名角色的外观', 'https://steamcommunity.com/app/285190/announcements/',
              'developer', ['经典先知玛卡、猎人戈古兹、死亡守望加百列；黑曜石骑士；自定义局开关'],
              '均按公开免费内容和现代版本。'),
    reference('LEARN', 'Relic 正式版菜单教学演示', 'https://www.youtube.com/watch?v=l3qzf8f7MXw', 'developer',
              ['自定义模式、精英选择、学说、菜单'], '围绕选择界面，不使用具体对局策略。'),
    reference('STORY', 'PC 本体 17 关完整实录', 'https://www.youtube.com/watch?v=kiiT60gGqsQ', 'firsthand_gameplay',
              ['塞浦路斯开篇、初登场的戈古兹和玛卡、第 8 关 None Left Behind、第 9 关、第 17 关 The Wayfarers'],
              '仅人物、章节顺序和过场。'),
    reference('FINALE', 'PC 实玩第 17 关与本体结局', 'https://www.youtube.com/watch?v=BeoLSNhzlXY',
              'firsthand_gameplay', ['收尾中加百列、戈古兹和玛卡同行，阿克隆预言线索回收'], '不使用交手或部署细节。'),
    reference('CUSTOM', 'Relic 设计师介绍自定义配色和徽记',
              'https://waywardstrategy.com/2017/04/19/army-customization/', 'developer',
              ['血鸦等预设、灵族方舟和兽人氏族配色、编辑颜色与徽记'], '只用发行版手册证明也已落地的内容。'),
    reference('REPLAY', 'Steam PC 局后录像入口实测',
              'https://steamcommunity.com/app/285190/discussions/0/1327844097133725293/', 'firsthand_gameplay',
              ['结算可保存或直接看录像，观看速度可改'], '只对应确有录像入口的对局。'),
    reference('CN', '中文玩家对本体和译名的记录', 'https://www.gcores.com/games/19978', 'firsthand_gameplay',
              ['战争黎明3 名称、阿克隆、戈古兹、玛卡及加百列中文常用名'], '中文商品标题仍是英文。'),
]


SLOTS = [
    ('战役选页亮了', '通过战役真实的奖励预览、存档与章节回访识别不同的推进动机。', [
        ('战役页的第 8 关显示玛卡的奖励，你只够玩一关。先拿她的外观，还是续上现有剧情？', 'REWARD STORY SAVE',
         [('回第 8 关，想把玛卡那件外观存下来', 'c'), ('续当前剧情，想知道阿克隆这条线接下来去哪', 's')]),
        ('有手动档，也有稍后的自动档。你会从旧一点的档重看前面那段，还是读自动档继续？', 'SAVE MENU',
         [('读旧档，想把前面没看清的剧情再接一遍', 's'), ('读自动档，想把这一关往后做完', 'q')]),
        ('第 1 关还显示可拿兽人的外观奖励，下一关是戈古兹视角。你现在进哪一关？', 'REWARD STORY STEAM',
         [('先拿第 1 关的外观，想把角色页增添一款造型', 'c'), ('进第 2 关，想看看兽人眼里这件事怎么开头', 'r')]),
    ]),
    ('精英页先改哪边', '从现行精英列表、学说分栏和预览中区分角色、收集和自定义动机。', [
        ('自定义局的精英页有三个栏位。你会先留住熟悉的加百列，还是换一个没养过的星际战士精英？', 'PAINT UPDATE STEAM',
         [('留加百列，想继续用这位熟悉的角色', 'r'), ('换一位没养过的，想看看他的成长奖励', 'g')]),
        ('精英页把精英学说和通用学说分开了。开自定义局前，你想先调哪一栏？', 'PAINT LEARN UPDATE',
         [('先调精英学说，想把自己常用的角色配清楚', 'b'), ('先调通用学说，想先看整套菜单如何配合', 'y')]),
        ('你在精英页打开了玛卡的造型。想先试已经解锁的典籍造型，还是换免费更新的经典先知造型？', 'FREE REWARD PAINT STEAM',
         [('试典籍造型，想用通关拿到的那款留个纪念', 'c'), ('换经典造型，想把之前认识的玛卡样子带回来', 'r')]),
    ]),
    ('自定义局开之前', '使用已开放的原生选项和自我熟悉路径，避免要求尝试在线对手。', [
        ('自定义局能关精英功能。你会先关掉，专心熟悉普通界面，还是留着顺便看精英栏？', 'FREE LEARN UPDATE',
         [('先关，想把界面简单一点再练', 't'), ('留着，想习惯同一张屏里的精英选项', 'i')]),
        ('人机房间能选择是否启用学说。你会沿用已有设定，还是关一次比较栏位变化？', 'FREE LEARN UPDATE',
         [('沿用，想按自己熟悉的配法多试一局', 'b'), ('先关一次，想确认有多少差别来自这项规则', 'f')]),
        ('新开自定义人机局，图标还没认全。你会先读学习页的百科，还是直接做一次教程？', 'MENU LEARN UPDATE',
         [('先读百科，想明白这族菜单写的是什么', 'p'), ('开教程，自己点过一遍才容易记住', 't')]),
    ]),
    ('阿克隆的故事从哪看', '在从同一块战役看三族的不同剧情中作选择，不假定剧情分支。', [
        ('战役已经通了前几关。要重看开头，你想回到塞浦路斯的加百列，还是回到戈古兹第一次独挑一章？', 'STORY STEAM',
         [('回加百列那章，想顺着血鸦的起点再看一遍', 's'), ('看戈古兹那章，想看同一个世界换成兽人怎么讲', 'r')]),
        ('战役第 4 关有戴头盔的约拿奖励，第 9 关又讲玛卡的预言。只能重玩一关，你选哪边？', 'REWARD STORY FINALE',
         [('回第 4 关，想补还没到手的约拿外观', 'c'), ('回第 9 关，想把玛卡和预言的线索弄清楚', 's')]),
        ('战役都通了，这次想从第 17 关重看三人会合，还是回开篇看他们各自的打算？', 'STORY FINALE STEAM',
         [('重回结尾，想专门看看三人怎么开始合作', 'o'), ('回开篇，想补上各自为什么会来阿克隆', 's')]),
    ]),
    ('改一款能看得见的样子', '在涂装、徽记、现有角色不同皮肤中区别风格与角色投入。', [
        ('涂装里有血鸦预设。你会沿用这套，还是另调一套自己的配色？', 'PAINT CUSTOM SAVE',
         [('用血鸦预设，想留住这部里最熟悉的队伍样子', 'r'), ('调一套自己的，想看相同模型换颜色是什么样', 'a')]),
        ('自定义的是灵族方舟配色。你想先挑徽记，还是先从预设里找一款合眼缘的底色？', 'PAINT CUSTOM SAVE',
         [('先挑徽记，想保留一个看得出身份的记号', 'r'), ('先找底色，想把整体外观搭好再加细节', 'a')]),
        ('有可跟随队色的精英皮肤，也有戈古兹的猎人造型。你会让精英配合队色，还是单独留一款？', 'PAINT SAVE FREE',
         [('先试随队色的皮肤，想让整套看起来统一', 'a'), ('给戈古兹留猎人造型，想保留他的个人特点', 'r')]),
    ]),
    ('资料页还剩一件事', '区分录像、个人记录与本体百科三个不同的入口。', [
        ('刚结束的对局给了看录像和存录像的选项。你会现在看一段，还是先存起来，等有空再看？', 'REPLAY MENU',
         [('现在看，还记得刚才哪个地方想回放确认', 'f'), ('先存下，这一局想留下当自己的记录', 'c')]),
        ('个人档案能翻历史，也能换刚拿到的第 4 关头像。你会先点哪边？', 'MENU REWARD',
         [('翻历史，想找出哪几场比之前玩得更顺', 'k'), ('换戴头盔的约拿头像，觉得这关值得留在档案上', 'a')]),
        ('学习页里有游戏百科和录像。刚在战役遇过帝国骑士，你想先读条目，还是打开已保存的人机录像？', 'MENU REPLAY STEAM',
         [('读条目，想知道这个模型在世界里是什么来历', 's'), ('看录像，想看当时那个大模型进场是什么感觉', 'f')]),
    ]),
    ('读得懂才继续', '比较模拟资源栏、任务目标与人物信息的第一眼关注点。', [
        ('从星际战士换到灵族那章，界面换了。你会先认资源栏的符号，还是先打开任务目标看剧情接到哪？', 'MENU STORY STEAM',
         [('先认资源栏，想弄清征用、电力和精英点各在哪', 'y'), ('先看目标，想知道这次轮到玛卡处理什么', 'q')]),
        ('兽人自定义局开好前，还能看精英页和百科。你想先确认戈古兹的资料，还是先看看兽人的整套图标？', 'LEARN MENU PAINT STEAM',
         [('先看戈古兹，想从认识的角色开始', 'r'), ('先认整套图标，想弄清这一族有哪些菜单', 'y')]),
        ('打完教学，想弄懂精英点的来源。你会翻游戏百科，还是进已有的人机录像看资源栏怎么变化？', 'MENU LEARN REPLAY',
         [('翻百科，把没看懂的资源说明读清楚', 'p'), ('看录像，用自己的对局记录把数字对上', 'f')]),
    ]),
    ('战役外的话题', '用角色培养、模式选择和免费外观区分下一步的安排。', [
        ('一位精英快到下个等级。你会继续用他积累经验，还是换去看另一族没养过的精英？', 'XP UPDATE PAINT',
         [('继续用他，想看接下来会开放哪个奖励', 'g'), ('换一族，想试另一边的角色页面和手感', 'i')]),
        ('游戏免费给了黑曜石骑士造型。你先去精英页看它，还是回战役拿还缺的头像？', 'FREE REWARD MENU',
         [('先看模型，想知道黑曜石款和原版差在哪', 'a'), ('继续战役，想拿下选页上还空着的头像', 'q')]),
        ('老精英已满 10 级。你会把它的成长外观装上，还是换一位低等级精英重新开一局？', 'XP UPDATE PAINT SAVE',
         [('先换上这个外观，想把练满的那个样子留下', 'c'), ('换位低等级的，喜欢再从头养一位', 'g')]),
    ]),
    ('三族轮到谁时记住了', '在三方交替的实际战役里回看人物和叙事感受。', [
        ('回想塞浦路斯开场，最记得的是加百列第一次登场，还是下一章突然切给戈古兹的感觉？', 'STORY STEAM',
         [('记得加百列，知道这趟血鸦会跟着谁走', 'r'), ('记得切给戈古兹，好奇同一件事另一边怎么说', 's')]),
        ('第 9 关过后，最让你留意的是玛卡对预言的新理解，还是她和戈古兹说话时的反差？', 'STORY FINALE STEAM',
         [('记得预言，说了几章的谜这时有了新解释', 'p'), ('记得两人的反差，很少见他们在同一段里周旋', 'o')]),
        ('第 17 关三人终于站在一起。你记得玛卡把预言串回开头，还是三位老对手能同行这件事？', 'FINALE STORY',
         [('想起玛卡，她把前面的伏笔带到了结尾', 's'), ('想起三人能同行，旧关系变了这一点最难忘', 'o')]),
    ]),
    ('头像和外观留哪套', '透过本体不同关卡与精英成长的实际收藏回顾。', [
        ('回头看第 17 关奖励，你更想留住档案里的加百列头像，还是他换上塔尔塔罗斯造型的样子？', 'REWARD MENU PAINT',
         [('留头像，希望别人一看档案就知道我玩到了哪', 'c'), ('留造型，喜欢他在那一关之后换了副样子', 'a')]),
        ('回想你做过的涂装，最想展示血鸦预设的老样子，还是后来改过徽记和颜色的版本？', 'PAINT CUSTOM SAVE',
         [('展示熟悉的血鸦，喜欢对应故事里那支队伍', 'r'), ('展示自己改的那套，想得起我是怎么挑颜色的', 'a')]),
        ('翻到免费角色外观时，你首先想回看经典先知玛卡，还是猎人戈古兹？', 'FREE STEAM STORY',
         [('看玛卡，第一眼就想起以前的经典形象', 's'), ('看戈古兹，喜欢猎人这款一眼就认得出的样子', 'a')]),
    ]),
    ('还想翻回哪一页', '在个人记录、精英档案和玩法设定中回忆自己常用的反馈。', [
        ('重翻一个很久没动的档案，你想先看当时保存的对局录像，还是入手的第一批战役奖励？', 'MENU REPLAY REWARD',
         [('先看录像，想知道现在回看会发现什么不同', 'f'), ('先看战役奖励，每款外观都记得是在哪关拿的', 'c')]),
        ('回忆某一位精英满级时，你最在意的是升到 10 级本身，还是终于拿到一直想换的外观？', 'XP UPDATE PAINT',
         [('在意满级，那个数字把一路积累都记下来了', 'g'), ('在意外观，终于能把这位角色换成喜欢的样子', 'a')]),
        ('回忆第一次在自定义局关掉学说或精英，你更记得新界面清楚了，还是两盘下来发现的变化？', 'FREE LEARN REPLAY',
         [('记得栏位干净了，终于能慢慢认清每个入口', 'y'), ('记得规则变了才看出差异，之后就想接着试', 'f')]),
    ]),
    ('再打开这部会先做什么', '以本体明确存在的重玩、浏览和成长选项收尾。', [
        ('再次打开游戏，你想先补第 1 关的改装暴风小子外观，还是重看玛卡参与的收尾一章？', 'REWARD STORY FINALE',
         [('先补外观，想把以前漏掉的几样也收回来', 'c'), ('重看收尾，想听这次看能不能读出新的意思', 's')]),
        ('如果给新人介绍这部，你会先放到阿克隆最后三人同框，还是打开涂装让他自己选队色？', 'FINALE PAINT CUSTOM',
         [('先看结尾那幕，最记得这部让谁站到了一起', 's'), ('让他先选颜色，喜欢看到别人做出来的不同配法', 'o')]),
        ('战役轮到过三个阵营。你更想重开熟悉的星际战士章节，还是去翻兽人和灵族的精英卡？', 'STORY PAINT UPDATE MENU',
         [('重看星际战士开场，喜欢回到最熟悉的一章', 'h'), ('翻其他两族的精英卡，想看看以前漏了谁', 'w')]),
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
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Windows Steam《战争黎明III》已经见过的本体战役和菜单体验回答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.dawn-of-war-iii', '战锤40,000：战争黎明III', ['steam-285190'],
    'Windows Steam 原版正式分支（public 8003163）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'App 285190，Windows 原生 PC 内容，Steam 公开分支 8003163（2022-01-14）。',
        '简中 Steam 商品为 Warhammer 40,000: Dawn of War III，玩家常用《战锤40K：战争黎明3》。',
        '采用 17 章三方交替故事、玩家档案、精英成长、自定义菜单和免费外观。骷髅货币以 2017-09-26 的移除为准。',
    ),
)]
