"""Original Windows Steam questionnaire for Rift of the NecroDancer."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/2073250/Rift_of_the_NecroDancer/?l=schinese'
OFFICIAL = 'https://braceyourselfgames.com/rift-of-the-necrodancer/'
STORY_PLAYTHROUGH = 'https://www.youtube.com/watch?v=EiKQu_h2sRo'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'RIFTNECRO_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam 简中 Windows 本体 · 节奏裂隙', STEAM,
           '2025-02-05 原生 Windows 发售，正式名节奏裂隙，单人；有主线、节奏裂隙、小游戏、头目和自定义乐谱。',
           '用原版已可玩的功能，排除《节奏地牢》本身、付费乐曲或抢先体验。', 'official_store'),
    source('RHYTHM', 'Brace Yourself Games 官方 · 裂隙、原谱和混音', OFFICIAL,
           '凯登丝跟随节奏处理轨道上的怪物；更换谱面难度；混音更新怪物组合并保留基础节奏。',
           '只用本体节拍游戏，不把混音当成录音或更换歌曲。', 'official_product'),
    source('DAILY', '开发者发布说明 · 每日挑战和混音',
           'https://braceyourselfgames.com/2024/11/25/the-rift-opens-february-5-2025/',
           '混音机制用不同怪物排法，日挑提供每日固定的体验和榜；正式 Steam 与更新均确认可玩。',
           '按本人已参加的日常玩法判断，不指定限时服饰、具体分数或活动当前可用。'),
    source('PRACTICE', '开发者正式更新 · 暂停进入练习',
           'https://steamcommunity.com/games/2073250/announcements/detail/517485982814044261',
           'PC 2026-02 正式补丁确认从普通曲目的暂停菜单进入练习；以可玩的普通谱为准。',
           '不引用测试分支的 Choreomap 练习或排行。'),
    source('TIMING', '官方 Steam v1.8.0 · 练习、判定和校准',
           'https://steamcommunity.com/games/2073250/announcements/detail/496081198026588283',
           '正式版有校准测试和早/晚判定显示；练习可指定一段，失误依然显示但生命用尽不结束谱面。',
           '只用正式游戏设置，付费曲和分支在范围外。'),
    source('SLOW', '开发者介绍 · 练习变速',
           'https://braceyourselfgames.com/2024/11/25/the-rift-opens-february-5-2025/',
           '正式发布说明确认练习模式能放慢；正式实际游戏有原速和慢速试听。',
           '只针对游戏练习模式的速度，不改变正式挑战。'),
    source('MONSTER', '开发团队答复及实装教程 · 带盾骷髅',
           'https://steamcommunity.com/app/2073250/discussions/0/4433318180989090980/',
           '开发者答复说明盾骷髅需分节拍处理；正式版对不同怪有独立教学和试打。',
           '不要求玩家背具体打法；用可核实的游戏怪物和节奏体验。'),
    source('TUTORIAL', '官方 Steam v1.15 · 额外内容里的独立教程',
           'https://steamcommunity.com/games/2073250/announcements/detail/705522044475802912',
           'Bestiary 在 Extras 里更名 Tutorials；有专门的怪物、陷阱、轨道跨边和非正拍教学；正式版有校准设置。',
           '按当前菜单字幕查找；不让题目依赖同公告内付费 OST Vol.2。'),
    source('MUSIC', 'Brace Yourself Games 原声与实际曲目实录',
           'https://store.steampowered.com/app/3203240/Rift_of_the_NecroDancer_OST__Volume_1/',
           '官方首发原声收录 Count Funkula、RAVEVENGE、Matriarch、Under the Thunder、Rift Within 和 Final Fugue。',
           '题目只用正式首发实录能看到的可玩原谱；不把原声专辑或 OST Vol.2 音乐包当作答题门槛。', 'publisher_press'),
    source('STORY', 'Windows 正式流程 · Dove、Nocturna 和 Reaper', STORY_PLAYTHROUGH,
           '正式实录 49:11 Lunch Rush，1:38:42 Matriarch，2:16:10 Reaper 头目；章节含角色对白、原谱、小游戏与头目。',
           '分清 Matriarch 是节奏曲、Reaper 是头目；题面只问已打过的关。', 'firsthand'),
    source('MINI', '本体游玩实录 · 瑜伽和汉堡午餐', 'https://www.youtube.com/watch?v=QhPyLWQBn3w',
           '正式流程的 25:48 A Bit of a Stretch 用瑜伽摆姿势，54:47 Lunch Rush 跟节拍做餐。',
           '这里只是游戏节奏玩法，不需要现实做操或烹饪经验。', 'firsthand'),
    source('EDITOR', 'Steam 免费配套工具 · 关卡编辑器', 'https://store.steampowered.com/app/3154920?l=schinese',
           '玩家可导入自己有权使用的音频并装配怪物、陷阱和食物，改变背景、实时预览和试玩自己的普通裂隙谱。',
           '工具随 Windows 游戏使用，默认为经典普通谱；新版测试功能、小游戏及头目制作不在题面。', 'official_store'),
    source('PROFILE', '官方 Steam v1.15 · 裂隙个人档案',
           'https://steamcommunity.com/games/2073250/announcements/detail/705522044475802912',
           '正式版有个人档案，可从已拥有项目选择要显示的统计、画框和物件。',
           '按本人已解锁的本体内容作答，不绑定限时徽章或付费阵容。'),
]


GROUPS = [
    ('先打一张哪类本体谱', '让曲目、难度和当下的玩歌目标对应。', [
        ('Count Funkula 的原谱和难度', '《Count Funkula》平时那张谱已经熟了。今天打同一张，还是升一档？',
         [('还是打熟谱，想把后半段老漏的几拍接起来', 't'), ('升一档，想看看同一首歌怎么重新排怪', 'i')], 'MUSIC RHYTHM'),
        ('Matriarch 或 Under the Thunder', '还有时间打一首。《Matriarch》和《Under the Thunder》都开了，你先选哪首？',
         [('Matriarch，想把上次没打好的那一段收拾掉', 'f'), ('Under the Thunder，想换一个还没读熟的节奏', 'i')], 'MUSIC STORY'),
        ('RAVEVENGE 用原谱或混音', '《RAVEVENGE》原谱打顺了。再来一局，你会照旧还是开混音？',
         [('照打原谱，想把已经记得的节奏玩完整', 'p'), ('开混音，想看看熟旋律配一批新怪是什么样', 'i')], 'MUSIC RHYTHM DAILY'),
    ]),
    ('怎么看明白一个新怪物', '用动画和专题教程还原真实学习过程。', [
        ('盾骷髅的半拍', '见到带盾骷髅就容易按早。你是先开它的教程，还是回熟歌试节拍？',
         [('开教程，想把盾和下一拍的关系看清楚', 'navigation_information_review'), ('回熟歌，想跟着自己听惯的节奏体会', 'p')], 'MONSTER TUTORIAL RHYTHM'),
        ('两个相邻轨的提示', '遇到会横向移动的怪时总看丢。你下一步准备怎么练？',
         [('找它的独立教程，先单看它怎么换轨', 'navigation_information_review'), ('挑刚才那首进练习，想把它和前后拍一起弄懂', 't')], 'TUTORIAL SLOW RHYTHM'),
        ('陷阱的专门课或按结果回曲', '课里有陷阱，原谱也遇到过。你想先过一遍单独展示，还是回到那段音乐练？',
         [('过单独展示，想顺一下自己当时没懂的规则', 'navigation_information_review'), ('回音乐里练，想看实际跟拍时哪里容易漏', 't')], 'TUTORIAL SLOW'),
    ]),
    ('音画对不上时先调哪里', '依赖经核实的校准、早晚判定和暂停菜单。', [
        ('新耳机后的拍点', '刚在电脑上换了耳机，熟歌也老觉得慢半拍。你先去校准，还是用熟歌再确认一遍？',
         [('去校准，想把声音和手上的节拍对回去', 'creative_edit_trial'), ('在同一首再打一遍，先分清是哪里别扭', 'navigation_information_review')], 'TIMING'),
        ('要不要看早晚提示', '一直听不出来自己是按早了还是按晚了。下一把要开界面提示吗？',
         [('开早晚提示，把两种偏差分着看一看', 'navigation_information_review'), ('先留原来画面，集中听音乐再试一次', 'p')], 'TIMING'),
        ('暂停转练习或者打到底', '一首歌到中间反复失手。你现在是从暂停进练习，还是照常打到这一把结束？',
         [('进练习，想慢下来看看中间怪是怎么排的', 'creative_edit_trial'), ('照常打完，想看看后面还有哪些地方要练', 'navigation_information_review')], 'PRACTICE TIMING SLOW'),
    ]),
    ('日挑和熟曲之间怎么分一局', '只用现有日挑、排行和混音的真实差别。', [
        ('当日谱或自己的原谱目标', '每日挑战刷出一张没玩过的谱，自己还有一首原谱想练。只够一局，你先打哪个？',
         [('日挑，喜欢大家在同一张新谱起步的感觉', 'r'), ('原谱，想把手上定了好几天的目标先做完', 'f')], 'DAILY RHYTHM'),
        ('日挑结算或下一首歌', '刚打完今日挑战，成绩能看了。你接下来是去看榜，还是回选曲？',
         [('看榜，想看看自己的成绩在今天排在哪里', 'management_status_review'), ('回选曲，想把余下时间用来听首喜欢的歌', 'pace_flexible')], 'DAILY RHYTHM'),
        ('混音的一遍和重复记熟原谱', '《Rift Within》已经通了，混音也能开。这次你准备拿它试什么？',
         [('开混音，想练不用预先记怪也能跟上的感觉', 'i'), ('重打原谱，想对比自己打同一张谱有没有进步', 't')], 'MUSIC RHYTHM DAILY'),
    ]),
    ('从剧情、头目和日常支线里选下一件', '将正式故事和小游戏放到独立场景中。', [
        ('看下一段或回头打 Reaper', 'Reaper 已经打过。你想再打一把熟悉他的节奏，还是接着看凯登丝的故事？',
         [('再打一把，想弄清那段自己为什么总慢', 't'), ('继续看故事，想知道过了这一幕又会去哪儿', 'a')], 'STEAM STORY'),
        ('瑜伽小游戏和谱面', '刚玩过瑜伽《A Bit of a Stretch》。接下来想把动作卡准，还是回去打一首裂隙？',
         [('留在瑜伽，想看看最容易漏的姿势能不能跟上', 'f'), ('回裂隙，把相同的拍感拿去读复杂点的谱', 'i')], 'MINI RHYTHM'),
        ('Lunch Rush 后还想玩一轮', '《Lunch Rush》刚做完一轮汉堡。你想重做一轮，还是看看接下来的剧情？',
         [('再做一轮，刚才有几次按得太早还想顺一下', 't'), ('往下看，我更想知道朋友后来在店里怎么样', 'a')], 'MINI STORY'),
    ]),
    ('练习模式是拆开练还是按一首走', '用正式练习速度和循环片段给出两种正常选法。', [
        ('保留原速或拆一段慢放', '《Under the Thunder》有一段总跟丢。进练习后，你先降速还是直接原速？',
         [('先降速，想看清三条线各在什么时候来', 'navigation_information_review'), ('先原速，想先把那段听成完整的一小节', 't')], 'SLOW TIMING MUSIC'),
        ('靠生命显示看短段或全曲', '练习里会显示失误，但不会因为掉完生命就停。你想只练卡住的段，还是过一遍全曲？',
         [('只练这一段，终于读清几拍就再往下走', 't'), ('过全曲，想知道自己还在哪些地方不稳', 'management_status_review')], 'TIMING SLOW'),
        ('慢速能过后返回正式谱', '慢速练习已经顺了。再开一次，你是先提速练，还是回正式谱试一次？',
         [('先在练习里提速，看看手能不能慢慢跟上', 't'), ('回正式谱，想知道现在完整打一遍会怎样', 'i')], 'SLOW PRACTICE'),
    ]),
    ('排自己的裂隙谱', '只采用正式编辑器可做的普通谱和试玩。', [
        ('先铺鼓点或找合适的怪', '在官方编辑器打开自己准备的音乐。你想先排一段怪物，还是先听一遍把重拍找出来？',
         [('先摆一段怪再预览，想看画面上会是什么样', 'creative_edit_trial'), ('先听重拍，想知道哪些位置值得留给怪物', 'navigation_information_review')], 'EDITOR'),
        ('试关或先改背景', '谱面已经能试玩，背景还是初始样子。你会先开一遍试玩，还是先配背景？',
         [('先试玩，想知道哪些怪排到一起还不够清楚', 'navigation_information_review'), ('先配背景，想看画面配这首歌有没有感觉', 'creative_edit_trial')], 'EDITOR'),
        ('试听变速段或改后面的怪', '自做谱的音乐中间有一次变速。你先预览这一段，还是继续往后摆怪？',
         [('先预览，想听听变速点和画面有没有对上', 'navigation_information_review'), ('先往后摆，想从头玩一遍时再一起改', 'pace_flexible')], 'EDITOR'),
    ]),
    ('给记录留下什么', '让已见档案或本体成绩产生一个清楚的选择。', [
        ('角色图像或游玩统计', '想整理裂隙个人档案。你会先换已经拿到的头像，还是挑一个统计放上去？',
         [('换头像，想让打开档案就看见自己喜欢的角色', 'creative_edit_trial'), ('挑统计，想留下最近确实打出来的一项纪录', 'game_recording')], 'PROFILE'),
        ('练过的谱或日挑的记录', '原谱刚打出个人好成绩，今天的日挑也打完了。两份结果你更想回看哪一个？',
         [('看原谱成绩，想记住是哪一首终于打顺了', 'game_recording'), ('看日挑结果，喜欢那次临时读完一张谱', 'i')], 'DAILY RHYTHM'),
        ('主线头像或另一件装饰', '档案里已经有喜欢的凯登丝头像和画框。你想先换哪一项？',
         [('换头像，想让它对应最近刚碰到的角色', 'a'), ('换画框，想试试和原来头像搭起来的感觉', 'creative_edit_trial')], 'PROFILE STEAM'),
    ]),
    ('回想最有节拍感的一次', '用实际原曲和头目模式回顾动作体验。', [
        ('第一次打完一首和第一次头目', '第一次把《Count Funkula》打到最后，和第一次过 Reaper，哪件事更让你想起这个游戏？',
         [('Count Funkula，最记得曲子和操作终于对上了', 'a'), ('Reaper，最记得当时把特殊节奏读懂了', 't')], 'MUSIC STORY'),
        ('听熟旋律或识别怪的变化', '玩《Matriarch》后再听这首歌，你先想起旋律，还是怪物在轨道里的拍子？',
         [('旋律，听到那里就知道自己为什么想玩这首', 'a'), ('轨道，记得熟悉一种怪之后整段都变清楚了', 'navigation_information_review')], 'MUSIC RHYTHM STORY'),
        ('RAVEVENGE 原谱与混音', '《RAVEVENGE》的原谱和混音都玩过。哪一把更容易让你想再来？',
         [('原谱，喜欢熟歌熟谱一段一段接起来的感觉', 'p'), ('混音，喜欢听着旧旋律却得现场读新东西', 'i')], 'MUSIC RHYTHM DAILY'),
    ]),
    ('回忆现代日常和裂隙故事里的一个瞬间', '根据原版情节与小游戏回顾个人兴趣。', [
        ('瑜伽课或汉堡午餐', '瑜伽课和午餐小游戏都打过。再想起凯登丝的现代生活，你先想到哪一幕？',
         [('瑜伽，记得屏幕里的人和音乐一起摆动作', 'a'), ('午餐，记得手忙脚乱几次，最后终于把单接顺', 't')], 'MINI STORY'),
        ('对白或 Nocturna 曲目', '回想 Nocturna 那章，先浮上来的是那段角色对白，还是《Matriarch》的音乐？',
         [('对白，记得人物说话时的表情比曲子更清楚', 'a'), ('音乐，还记得哪一段开始自己试着跟上', 'game_recording')], 'STORY MUSIC'),
        ('平常的小事还是新世界的头目', '和朋友聊这游戏时，你先想讲打头目，还是讲瑜伽课、做汉堡这些日常？',
         [('讲头目，觉得那种特殊的节拍最有这游戏的样子', 't'), ('讲日常，想让他听听唱着拍子也会做这些小事', 'a')], 'MINI STORY STEAM'),
    ]),
    ('回忆看懂一个难点的过程', '用教学、早晚提示和自由练习回想自己怎么学。', [
        ('盾骷髅教学或曲里过了', '盾骷髅终于会打以后，让你记得的是看懂教程那一下，还是放到熟曲也打出来？',
         [('教程那一下，规则一下子能和节拍对上', 'navigation_information_review'), ('熟曲那把，真的遇到时能做出来很开心', 't')], 'MONSTER TUTORIAL RHYTHM'),
        ('慢速和原速的成就感', '你有一段先用慢速练，后来在原速下打过。哪一个进展更让你觉得值得？',
         [('慢速看懂，喜欢把原来糊成一团的拍拆开', 'navigation_information_review'), ('原速打过，记得自己终于跟上整段', 't')], 'SLOW TIMING'),
        ('校准前后的手感', '试过校准，也专门改过早晚提示。哪一种变化让你以后更爱打开设置？',
         [('校准，喜欢音乐和按键能落到自己想要的位置', 'creative_edit_trial'), ('提示，想看清失手通常是早还是晚', 'management_status_review')], 'TIMING'),
    ]),
    ('回顾日挑和做谱哪个更想再试', '按本体正式工具和结果回顾自选目标。', [
        ('实打作品和打每日挑战', '自己做的普通谱试过一遍，也打过当天的挑战。下次有空更想先做哪件？',
         [('再试自己的谱，想听哪里还能排得更好', 'creative_edit_trial'), ('试当天挑战，喜欢事前不知道怎么排怪', 'i')], 'EDITOR DAILY'),
        ('成绩和角色的画', '个人档案添过角色图，也摆过一项成绩。哪一项更像你想给这个游戏留下的纪念？',
         [('角色图，看到它就能想起走过的那段故事', 'a'), ('成绩，能找回我第一次把那首歌打完的感觉', 'game_recording')], 'PROFILE STORY'),
        ('一段自己排的怪或一张本体谱', '想起自己排过的一段怪和练过的《Final Fugue》。过一阵你更想回到哪个？',
         [('回编辑器，喜欢一边听一边改出自己的节奏', 'creative_edit_trial'), ('回本体曲，想找回曾经一拍一拍练熟的手感', 't')], 'EDITOR MUSIC RHYTHM'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'RIFTNECROPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'RIFTNECRO_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人体验过的 Steam 正式本体原谱、玩法、故事和配套编辑器功能回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='riftofthenecrodancerpc', title='节奏裂隙', game_ids=['steam-2073250'],
              scope='原生 Steam Windows 本体与其正式配套免费关卡编辑器，包含原谱、剧情、头目、小游戏与每日挑战。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['PC 2025 年正式独立作品；简中正式名《节奏裂隙》，范围与《节奏地牢》分开。',
                               '本体编辑只用发行版普通自制谱功能；测试中的 Choreomaps、分栏等新编辑能力，以及付费曲包均未采用。',
                               '榜单档案、日挑和曲目解锁以本人遇到的内容为前提；未以限时活动为答题条件。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='节奏裂隙 · Steam PC', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
