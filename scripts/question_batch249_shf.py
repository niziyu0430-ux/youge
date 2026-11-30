"""SILENT HILL f (Steam 2947440): authored decisions in Ebisugaoka and the Dark Shrine."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {
        **source('SHF249_' + key, title, url, kind, supports, limits),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source('PRODUCT', 'KONAMI 中文产品介绍：雏子与戎之丘',
            'https://www.konami.com/games/asia/cns/products/silenthill_f/', 'official_product',
            '确认中文名词戎之丘、雏子、浓雾、探索和解谜|PC/Steam 版存在',
            '只采用本作设定；官网与 Steam 描述对主角姓氏用字有差异，题中统一简称雏子。'),
    _source('HANDS', 'PlayStation 繁中第一手试玩：小镇、稻草人与绘马',
            'https://blog.zh-hant.playstation.com/?p=26792', 'firsthand_gameplay_reference',
            '戎之丘窄巷、高低差、可转动镜头、雾与彼岸花|稻草人与绘马谜题|各世界的近身怪物和武器耐久差别',
            '试玩范围只作跨平台本体共通机制参考；不使用手柄键位、怪物术语或伤害数字。'),
    _source('FINAL', 'PlayStation 正式版上手：祠堂、信仰与手记',
            'https://blog.playstation.com/?p=409635', 'firsthand_gameplay_reference',
            '食物可留作补给或供奉换信仰|祠堂用信仰恢复理智或换护身符|空白绘马提高生命、理智、体力上限或护身符栏|手记含人物、谜题线索和雏子的变化|异界要寻找并摆放祭品|回避、耐久与新游戏+',
            '作者实际体验正式版。只取共通的界面和本体玩法；具体恢复项目或可选栏位以题面已显示为准。'),
    _source('FIELD', 'PC Gamer 戎之丘稻田实机与画面',
            'https://www.pcgamer.com/games/horror/silent-hill-f-scarecrow-field-puzzle-solution/',
            'firsthand_gameplay_reference',
            '稻草人脸上的字条、造型与站位形成谜面|稻草人有多轮选择，不同谜题难度改变字条和答案',
            '只用画面展示的谜面和动作，题目不考固定答案或具体成就。'),
    _source('SCHOOL', 'PC Gamer 戎之丘中学实机与画面',
            'https://www.pcgamer.com/games/horror/silent-hill-f-school-puzzles-walkthrough/',
            'firsthand_gameplay_reference',
            '中学后门、楼梯钥匙与庭院探索|教室中谜箱、线索与数字储物柜|其他柜可提供道具，不都是主线门槛',
            '只采用出现过的校舍物件和自拟行动取舍；不采用固定密码或跨难度答案。'),
    _source('ALTAR', 'Silent Hill Memories 异界神社首段游玩记录',
            'https://www.silenthillmemories.net/shf/walkthrough_02_dark_shrine_path_en.htm',
            'firsthand_gameplay_reference',
            '雏子在异界神社醒来并遇到祭坛|祭坛有诗句、供品和带标记的基座|谜题难度影响可用的标记线索',
            '以 PlayStation 正式版实玩对照祭品摆放。动作只涉及虚构祭坛谜题，不提供谜底。'),
    _source('DESIGN', 'NeoBards 开发者：耐久、专注与避开怪物的取舍',
            'https://blog.playstation.com/2026/03/11/how-silent-hill-f-developers-crafted-tense-melee-only-combat/',
            'developer_explanation',
            '武器耐久下降会改变遇怪选择|专注与理智构成虚构游戏内资源制约',
            '只用消耗和回避的游戏取舍；不复述具体攻击方法。'),
    _source('ACH', 'Steam 官方成就：护身符、档案与双难度',
            'https://steamcommunity.com/achievements/2947440', 'official_achievement_list',
            '本体可收集祠堂护身符、隐藏护身符、咲子日记及其他系列文件|动作和解谜分别有难度目标',
            '仅核对目标与收集类别，不引用比例、不由成就判断能力。'),
    _source('NG', 'KONAMI 1.10 更新：动作难度与新游戏+跳过提示',
            'https://www.konami.com/games/silenthill/f/news/us/en/patch-note_v110', 'official_patch_notes',
            'Steam 1.10 加入 Casual 动作难度|二周目解开壁画机关并完成指定目标后可跳过一段',
            '选项只在提示真正出现时使用；题目不假定跳过后保留或丢失特定物品。'),
    _source('COSTUME', 'KONAMI 1.20 更新：祠堂换装',
            'https://www.konami.com/games/silenthill/f/news/eu/en/patch-note_v120', 'official_patch_notes',
            '1.20 有联动免费外观|安装并拥有后，可在祠堂切换已可用的服装',
            '换装只作已拥有且换装栏开放时的替代情境；不要求付费、预购或拥有另一作。'),
    _source('AUDIO', 'KONAMI 技术支持产品介绍：雾中小镇与异界配乐',
            'https://eu-support.konami.com/hc/en-gb/articles/35131319445783-SILENT-HILL-f',
            'official_product',
            '雾中戎之丘与异界的视觉和配乐有明确区别|两边均属同一作的虚构场景',
            '只问玩家亲自留意的音画和角色印象，不假定特定音乐触发或情节结局。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        ordered_choices = choices[offset:] + choices[:offset]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'source_ids': ['SHF249_' + key for key in references.split()],
            'modes': [],
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'options': [
                {'id': label_id, 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for label_id, (label, signal) in zip('ABCD', ordered_choices)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '仅按本人玩过的场景作答。看重哪项和是否通关、解对或赢得成就无关。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


QUESTIONS = [
    _slot(1, '雾里的去向', '分辨陌生路线探索、推进已知线索与体验场景。', (
        ('窄巷和正路', '戎之丘起雾了。正路还认得，屋旁窄巷也能走。你先往哪边去？', 'PRODUCT HANDS', (
            ('进窄巷，看看它通到哪', 'w'), ('走认得的正路，先往目的地去', 'stated_objective_progress'),
        )),
        ('巷子拐角', '戎之丘的巷口有个盲弯。前路一眼看不全，刚走过的街也还通着。你怎么走？', 'HANDS', (
            ('站在原地，先听弯后有没有动静', 'navigation_information_review'),
            ('退回刚走过的街，再用自己熟悉的路线', 'h'),
            ('走近拐角，看窄巷后头是什么', 'w'),
        )),
        ('林边房屋', '雏子走到林边，雾刚漫到一排房屋。附近还安全。你会怎么走这几步？', 'HANDS', (
            ('转镜头看看雾是怎么遮住房屋的', 'a'), ('沿路继续走，看看过了这排房子还有什么', 'w'),
        )),
    )),
    _slot(2, '祠堂前的食物', '区分即用补给、留存与转换为另一种用途。', (
        ('把食物留下还是供奉', '你到了祠堂。背包里的食物既能留作补给，也能供奉换信仰。你会怎么用？', 'FINAL', (
            ('带在身上，留给下次缺补给的时候', 'survival_status_review'),
            ('现在供奉，先攒想换的护身符', 'g'),
        )),
        ('血量没满的取舍', '雏子刚到祠堂，血量没满。你手边有能回血的食物，也能拿它供奉。你会怎么做？', 'FINAL', (
            ('现在吃掉，带着更多血量出发', 'survival_status_review'),
            ('拿去供奉，留出信仰给护身符', 'g'),
        )),
        ('信仰怎么花', '你手里的信仰够一笔开销。祠堂能恢复理智，也能换还没拿过的护身符。先花在哪？', 'FINAL ACH', (
            ('先把理智补回来再走', 'survival_status_review'), ('先换这枚没拿过的护身符', 'c'),
        )),
    )),
    _slot(3, '空白绘马给哪一项', '区分配装、长期成长以及为眼前路段留资源。', (
        ('第一个空白绘马', '你带着空白绘马回祠堂。生命和体力上限都能升，这次只够选一项。你先升哪项？', 'FINAL ACH', (
            ('升生命，下段雾路多一点容错余量', 'survival_status_review'),
            ('升体力，想多留出几次闪躲的余量', 'b'),
        )),
        ('理智还是护身符栏', '空白绘马可以用来升理智上限或加护身符栏。你已经有想一起装备的护身符。先选哪边？', 'FINAL', (
            ('开栏位，把手里的护身符搭起来', 'b'), ('先升理智，给专注多留余量', 'g'),
        )),
        ('这枚空白绘马用不用', '手里的空白绘马够用一次。你还没决定下段更缺体力还是理智。到了祠堂，你怎么花？', 'FINAL', (
            ('先升体力，按自己已经常用的闪躲来', 'b'),
            ('先留下，走一段再看哪项真正不够', 'survival_status_review'),
        )),
    )),
    _slot(4, '让谜面说话', '分辨观察核对、试解猜想与对文字叙事的兴趣。', (
        ('稻田第一张字条', '稻田里，第一个稻草人的脸上贴着字条。雾里还有几具不同姿态的稻草人。你从哪里下手？', 'HANDS FIELD', (
            ('挨个看姿势，找和字条相合的那一个', 'game_reference_first'),
            ('按自己对字条的理解，先试最像的那个', 'p'),
            ('多读一遍字条，想想这句话像谁对雏子说的', 's'),
        )),
        ('稻田下一轮', '你过了一轮稻草人。前面又有一张新字条，站位也变了。你先看什么？', 'FIELD', (
            ('先找这轮姿势、视线的差别', 'game_reference_first'),
            ('看新字条怎样接着上一句，再拿这个猜法试', 'p'),
        )),
        ('祭坛第一次读诗', '异界神社的祭坛前有首诗，供品还没摆上。你先看诗，还是先看供品？', 'ALTAR FINAL', (
            ('读诗，弄清祭坛要雏子做什么', 'game_reference_first'),
            ('拿起供品看看，找能和底座对应的细节', 'p'),
        )),
    )),
    _slot(5, '缺一条线索时', '分辨先推进目标、寻找线索与主动试解。', (
        ('储物柜与剩下的便条', '戎之丘中学的储物柜要输密码。你手上有一条线索，附近还有没查的教室。你会先做什么？', 'SCHOOL FINAL', (
            ('先按现有线索推一组密码，去试柜门', 'p'),
            ('再去教室找便条，把线索对齐再试', 'game_reference_first'),
        )),
        ('已经摸到关键储物柜的线索', '你已有打开关键储物柜的线索。旁边还有可以解的柜子。你会先开哪个？', 'SCHOOL', (
            ('先开有钥匙线索的那个，接着找后门出口', 'stated_objective_progress'),
            ('先试旁边的柜子，想把没开过的柜子也翻完', 'c'),
        )),
        ('小镇里的新线索', '在戎之丘，你刚找到一条记进雏子手记的线索。前面还有没走过的街。你先做什么？', 'HANDS FINAL', (
            ('翻开手记，看看新线索和前面的记载能否对上', 'game_reference_first'),
            ('去没走过的街，看看下一段能发现什么', 'w'),
        )),
    )),
    _slot(6, '异界神社的物件', '分辨看细节、动手试组与主动留意视觉叙事。', (
        ('手里的祭品和空底座', '你到了异界神社的祭坛。供品和空底座都找到了，眼下还差配对。你打算先做什么？', 'ALTAR FINAL', (
            ('逐件对照供品和底座，先排除不符的', 'game_reference_first'),
            ('先放上最有把握的一件，再处理其他的', 'p'),
            ('先看这几件供品为什么被放在同一场仪式里', 's'),
        )),
        ('库房成排绘马', '异界神社里，眼前是一排能查看的绘马。你有线索了。你打算怎么看？', 'HANDS', (
            ('按手里那条线索，直找相符的一块', 'stated_objective_progress'),
            ('沿着挂架慢慢看，留意容易漏掉的图样', 'a'),
        )),
        ('难度改了的祭坛', '你换了谜题难度再玩，发现祭坛底座的标记跟记忆里不同。你怎么起手？', 'ALTAR', (
            ('先认清这一轮多了什么新标记，再配对', 'feedback_engine'),
            ('直接翻看一件供品，试试手上的新猜法', 'p'),
        )),
    )),
    _slot(7, '怪物挡路时', '记录回避消耗、练手或观察游戏反馈的取舍。', (
        ('耐久见底的窄巷', '戎之丘窄巷里有怪物，手上武器快坏了。另一条巷子也能走。你会怎么过？', 'DESIGN HANDS FINAL', (
            ('走另一条巷，把这点耐久留给后面', 'survival_status_review'),
            ('先看看它会不会离开，等这条路空出来', 'navigation_information_review'),
        )),
        ('还有退路的交会', '拐进戎之丘的小街，雏子碰上怪物，背后的路还没被堵。你会怎么过这一段？', 'HANDS FINAL', (
            ('先退回去，找一条不用正面碰上的路', 'navigation_information_review'),
            ('留在这儿试一次游戏里的闪躲时机', 't'),
        )),
        ('理智条已见底', '异界里，雏子的理智快见底了。出口还能走，眼前怪物的动作看不清。你先怎么选？', 'DESIGN FINAL', (
            ('先去出口，保住剩下的理智', 'survival_status_review'),
            ('在安全距离停一下，看清是哪个动作让理智掉得快', 'f'),
        )),
    )),
    _slot(8, '祠堂换装和配装', '分辨保留习惯、按路线配装及造型表达。', (
        ('换一枚护身符', '出祠堂前，你只有一个护身符位置。手上有一直戴的，也有能降低被怪物发现几率的。带哪个？', 'FINAL', (
            ('换成更适合躲怪的一枚', 'b'), ('带自己一直用的，保留熟悉的走法', 'h'),
        )),
        ('栏位满时找到隐藏护身符', '你找到一枚隐藏护身符，栏位却都占满了。现在会动原来的搭配吗？', 'FINAL ACH', (
            ('换上一枚新符，走一段看看差别', 'f'),
            ('保留手上的搭配，等开了新栏再试', 'b'),
        )),
        ('祠堂里的换装菜单', '你在祠堂，看见雏子的换装菜单。现在能选默认校服，也能选自己已有的联动服装。怎么出发？', 'COSTUME', (
            ('换一套，看新装在雾里是什么样', 'a'),
            ('穿回雏子的默认衣服，延续原来的感觉', 'r'),
            ('先关菜单，接着走现在的剧情', 'stated_objective_progress'),
        )),
    )),
    _slot(9, '手记里停下来的一页', '分辨为故事重读、为谜题找线索与补全收集。', (
        ('重翻雏子的手记', '回想你在《SILENT HILL f》翻雏子的手记时，主要是为了做什么？', 'FINAL', (
            ('重读角色条目，想看她怎么看几个朋友', 's'),
            ('回去找记下来的谜面，接着解手上的谜题', 'p'),
        )),
        ('咲子的日记', '回想你捡到咲子日记的那一段。当时是什么让你继续读或继续找？', 'ACH FINAL', (
            ('想知道她自己是怎么看身边这些人的', 's'),
            ('发现日记是分开的，想把缺页都找齐', 'c'),
        )),
        ('学校里的便条', '回想在中学找到的便条。你当时把注意力放在哪？', 'SCHOOL FINAL', (
            ('先找便条中能解储物柜的那部分', 'p'),
            ('顺着便条读几个人的关系', 's'),
        )),
    )),
    _slot(10, '愿意再回去的一处', '记录为了未知、补收集或熟悉体验而返回的理由。', (
        ('回看小镇的雾', '回想离开前，你在戎之丘窄巷多停的那一次。你当时为什么没有直接走？', 'HANDS PRODUCT', (
            ('还有一截旁路没去过，想看看通到哪', 'w'),
            ('想再看一眼熟悉的街道被雾遮住的样子', 'h'),
        )),
        ('回到学校放着的柜子前', '回想你在中学的储物柜前多花的时间。哪一件事更像你实际做过的？', 'SCHOOL', (
            ('去试没必要开的柜子，想找齐里面的东西', 'c'),
            ('反复对照那条便条，只想自己把密码推出来', 'p'),
        )),
        ('祠堂的收获', '回想你带着信仰回到祠堂的一次。那趟最让你惦记的是什么？', 'FINAL ACH', (
            ('终于能把想要的护身符收进来', 'c'),
            ('能用新护身符换一种适合自己的搭配', 'b'),
        )),
    )),
    _slot(11, '给下一次游玩留的目标', '区分剧情续探、规则挑战和多周目节奏偏好。', (
        ('第一次开始新游戏+', '回想一周目结束后，你如果接着玩过新游戏+，最早定下的目标是什么？', 'FINAL ACH NG', (
            ('去找第一次没看到的故事和结局', 's'),
            ('按自己选的解谜难度打一轮，想看能否独立解出来', 't'),
            ('补齐第一次没找到的护身符', 'c'),
        )),
        ('出现跳过选项的那次', '回想二周目解完壁画题后出现的跳过提示。你记得自己当时怎么选的吗？', 'NG FINAL', (
            ('跳过熟段，把时间留给没看过的剧情', 's'),
            ('照常玩完，想把熟悉的那段再亲自走一遍', 'h'),
        )),
        ('首周目选难度', '回想第一次设置动作难度和解谜难度时，你更在意哪一边能符合自己的玩法？', 'ACH NG', (
            ('先把动作难度调到舒服的档，好跟着雏子的故事走', 's'),
            ('先选自己想挑战的解谜档，愿意多花时间猜谜底', 'p'),
            ('先挑愿意练的动作档，想练熟游戏里的闪躲', 't'),
        )),
    )),
    _slot(12, '音画或角色记忆', '区分对声音、构图和角色感受的投入。', (
        ('雾吞进街巷', '回想彼岸花在戎之丘出现后的那段路。下面哪件事是你曾特意停下来留意的？', 'HANDS AUDIO', (
            ('转了镜头，看花和狭窄街巷怎样排在一处', 'a'),
            ('停下来听那段声音怎样把熟悉的街变得陌生', 'h'),
            ('想雏子刚见过朋友，眼前的小镇怎么就变了', 'r'),
        )),
        ('刚到异界那段', '回想第一次走进异界神社。你曾主动把注意力放在哪？', 'FINAL AUDIO', (
            ('听神社里的音乐和小镇雾里的声音有何不同', 'a'),
            ('看一件以前没认出的祭品，想弄懂它的来历', 'w'),
            ('回想雏子看到这地方时，已经经历过哪些事', 'r'),
        )),
        ('熟人和怪物', '回想你看到稻田的稻草人、又想起雏子的朋友时，曾多留意哪一处？', 'HANDS FIELD', (
            ('看稻草人的姿态和衣着，想记住这片稻田的画面', 'a'),
            ('注意字条里的说话语气，想辨出朋友们的影子', 's'),
        )),
    )),
]


PACKS = [pack(
    'shfpc249', 'SILENT HILL f', ['steam-2947440'],
    'Steam 单人本体：戎之丘、异界神社与已体验的新游戏+', QUESTIONS,
    notes=(
        '含题位级替代情境。若未到学校、未换装或未开启新游戏+，请换到已亲自体验的情境。',
        '题目按本体界面和游戏内资源编写。单独标明了 1.10 新游戏+ 跳过提示、1.20 已有外观。',
    ),
)]
PACKS[0]['author_review'] = 'source_checked_and_editorially_revised'
