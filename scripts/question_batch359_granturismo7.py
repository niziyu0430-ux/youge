"""Gran Turismo 7 on PlayStation 4 and PlayStation 5."""

from question_authoring import SIGNALS


GT = 'https://www.gran-turismo.com/cn'
GUIDE = f'{GT}/gt7/manual'
PROD = f'{GT}/products/gt7/'
PLAYSTATION = 'https://www.playstation.com/zh-hans-hk/games/gran-turismo-7/'


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'GT7_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('IDENTITY', 'PlayStation 香港简中 · 跑车浪漫旅 7', PLAYSTATION,
           'PlayStation 4 与 PlayStation 5 正式原生版本，香港简中页面用《跑车浪漫旅 7》，提供简体及繁体中文。',
           '目录原有“GT赛车7”保留通称，不能写成原生 PC。PS VR2、DualSense 特项和 Sophy 不作共同题。'),
    source('HANT', 'PlayStation 台湾 · 跑車浪漫旅 7',
           'https://www.playstation.com/zh-hant-tw/games/gran-turismo-7/',
           '台湾繁中显示“跑車浪漫旅 7”，确认 PS4 和 PS5 共通本体以及 PS5 附加内容区别。',
           '不使用地区性版本促销。'),
    source('MAP', 'Polyphony Digital · 咖啡厅、车库和世界地图',
           'https://www.gran-turismo.com/gb/gt7/manual/gtworld/03',
           '开始先访问二手车，菜单书推进解锁场馆，有指向目标场馆的指南针；车库换正在用的车。',
           '不假定一个全新档已有各菜单，不列选购价格和特典。'),
    source('STATE', 'Polyphony Digital · GT7 本体系统与联网要求',
           f'{GT}/news/00_1796083.html',
           '自定义竞赛可调天气和圈数；涂装、展厅、汽车摄影与音乐回放本体有。赛车和主要进度、档案需网络。',
           '单人并非完全断网可玩。仅问本人已用过的本体栏目，不依赖在线对手或线上排行榜。'),
    source('BOOKS', 'Polyphony Digital · 咖啡厅主线与追加菜单例',
           'https://www.gran-turismo.com/gb/gt7/news/00_1344644.html',
           '第 39 号世界 GT 系列赛看完结局后出现后续菜单；Silvia 姊妹和收藏 Corvette 等开放另有等级条件。',
           '条件满足时使用，不能在新档默认已有。'),
    source('RECORD', 'GT7 首发亲玩 · 从菜单书 1 到 15',
           'https://www.youtube.com/watch?v=uPPMfoo5J3c',
           'PlayStation GT7 亲玩展示早期二手车、日本小型车收藏与咖啡厅推进。',
           '用于核对初始任务名字和亲历情景，不拿 PS5 的画质设置当作 PS4 通用。', 'firsthand'),
    source('LICENCE', 'Polyphony Digital · 驾照和赛道体验',
           f'{GT}/gt7/news/00_5412323.html',
           '驾照、赛道体验有演示幽灵车；赛道体验按区段选择，并有全部完成和不同牌级。',
           '这里只用游戏中练习、界面和计时，不讨论实际道路驾驶。'),
    source('MASTER', 'Polyphony Digital · 1.40 大师驾照',
           'https://www.gran-turismo.com/gb/gt7/news/00_5630146.html',
           '普通驾照完成后可以玩大师驾照；可在原本的驾驶训练入口查看。',
           '不把大师驾照描述为普通早期就可挑战。'),
    source('CUSTOM', 'Polyphony Digital · 自定义竞赛配置存取',
           f'{GT}/gt7/news/00_3942234.html',
           '自定义约束可保存和读取，有车库车辆对手选择；跨赛道读取会保留部分设置并重新确定时间和天气。',
           '只问已显现菜单的自定义竞赛，不写性能调校规格或转弯动作。'),
    source('MUSIC', 'Polyphony Digital · 音乐拉力赛节拍和目标',
           'https://www.gran-turismo.com/us/gt7/manual/grandtop/02',
           '音乐拉力赛按歌曲选赛段，界面显示目标距离、最好距离、当前节拍和歌曲进度。过检查点可补充节拍。',
           '不要求游戏联网记录榜，不把听歌当成实际开车建议。'),
    source('PHOTO', 'Polyphony Digital · 风景摄影、赛事照片和音乐回放', PROD,
           '风景可选择拍摄地点、摆放车辆并定义照片效果；竞赛照片得自回放。普通回放与音乐自动切换镜头为独立方式。',
           '不以 PS VR2、光追为通用；不要求公开分享图片。'),
    source('ART', 'Polyphony Digital · 涂装菜单、相片与展厅', f'{GUIDE}/myprofile/01',
           '可保存涂装、头盔、比赛服与照片；涂装实际包含喷漆和贴花。',
           '只问自选样式及查看保存，外部素材上传及联网社区作为范围外。'),
    source('LOCAL', 'Polyphony Digital · 分屏选车、圈数与条件', f'{GUIDE}/multiplayer/01',
           'PS4 本地最多两人，PS5 更新后最多四人；可以选出租车、车库先标收藏的车、比赛圈数和赛道条件。',
           '共通题使用两人。不要推断从断网状态就能进入世界地图。'),
    source('WTC', 'Polyphony Digital · 东京、勒芒和撒丁岛虚拟赛事', f'{GT}/gt7/news/00_5412323.html',
           '世界房车赛 600 可在东京高速公路东部顺时针，700 在勒芒，800 在撒丁岛 A。',
           '地点只指游戏内赛事，不描述实地开车或绕行方式。'),
    source('EXTRA', 'Polyphony Digital · 小米车型与品牌历史页', f'{GT}/gt7/news/00_8422608.html',
           '1.67 本体发放 Xiaomi SU7 Ultra ’25、Xiaomi 品牌中心频道与博物馆；同时有全景山 800 赛事和新赛道体验。',
           '只按本机实际安装并可访问的车或非限时历史资料设问，不暗示所有发布版本都已存在。'),
    source('PS5', 'Polyphony Digital · PS5 独占扩展内容', 'https://www.gran-turismo.com/us/products/gt7/powerpack/',
           'Power Pack 是 PS5 的单独付费扩展；官方共通本体题不用它。',
           'PS5 专有 Sophy 和 VR 也不用于本题。'),
]


GROUPS = [
    ('咖啡厅菜单想从哪一页走', '真实目录、收集、世界地图入口。', [
        ('第一份菜单里的日本小型车', '咖啡厅要收齐日本小型车。你顺着地图标记去拿下一辆，还是先继续用手边这辆跑一场？',
         [('顺着标记去，想先把这份车单凑齐', 'c'), ('用手边那辆，想先熟悉自己挑的第一台车', 't')], 'MAP RECORD'),
        ('见了结局后选赛或收车', '世界 GT 系列赛结束，追加菜单开了。你先看 Corvette 收藏，还是去看看新赛事？',
         [('先找收藏，想把自己的车库补成一整个系列', 'c'), ('去看赛事，想先感受赛道还有哪些玩法', 'i')], 'BOOKS MAP'),
        ('交车单后听故事或先去下一站', '菜单书已经完成。你在咖啡厅听完这几辆车的故事，还是先点新的菜单书？',
         [('听完，想知道这几辆为什么会放到同一页', 's'), ('看下一页，好奇下一站会开哪里', 'i')], 'MAP STATE BOOKS'),
    ]),
    ('下一辆车先去哪里找', '车辆获取位置和读完汽车故事的不同路线。', [
        ('二手车还是品牌中心', '车库想添一辆。你先去二手车看看今天有谁，还是去品牌中心查自己已经选好的型号？',
         [('看二手车，想看看会不会碰上意料之外的款', 'i'), ('去品牌中心，有一辆车我已经看了很久', 'c')], 'MAP STATE'),
        ('准备玩或进品牌博物馆', '你在品牌中心看到了小米 SU7 Ultra。你先翻小米博物馆，还是回车库选一辆现成的车去玩？',
         [('先翻博物馆，想知道它为什么会出现在这作', 's'), ('回车库，这次只想把已经选过的车拿来跑一场', 't')], 'EXTRA MAP'),
        ('保留已有车还是挑收藏用车', '咖啡厅下一页还缺一辆车。你先把它找齐，还是把游戏点数留给自己想开的车？',
         [('先找齐，想看这页最后把哪些车连起来', 'c'), ('留点数，想等那辆车在允许的赛事用起来', 'pace_flexible')], 'MAP BOOKS STATE'),
    ]),
    ('驾照和赛道先过哪一段', '赛道体验、牌级、演示车和大师驾照的分途。', [
        ('铜牌后继续或留下刷新', '驾照刚拿到铜牌。你进入下一项，还是留在这一项把自己的时间再往前挪一点？',
         [('进下一项，想看看接下来会出什么题', 'i'), ('留这里，想知道自己刚才还有多少余量', 't')], 'LICENCE MASTER'),
        ('先分段或先一整圈', '在赛道体验里，选一个区段单练和跑一整圈都亮着。你先点哪个？',
         [('练区段，想把常卡住的地方单独记清楚', 't'), ('跑整圈，想先知道这些区段是怎么接到一起的', 'w')], 'LICENCE STATE'),
        ('大师新关或看演示车', '普通驾照已经做完。你直接开大师驾照第一项，还是回到熟悉的项目对照演示幽灵车？',
         [('开新项，想看看这一级换了什么条件', 'i'), ('看演示车，想补上刚才总差一点的地方', 'navigation_information_review')], 'MASTER LICENCE'),
    ]),
    ('这场要怎么设', '自定义竞赛用同一游戏菜单配置，避免真实设置。', [
        ('天气变化或固定晴天', '自定义竞赛准备开第二场。你保持晴天再比一遍，还是换成会变化的天气？',
         [('保持晴天，想把这场和上一场直接对起来', 'game_recording'), ('换变化天气，想看看同一赛道会变成什么样', 'i')], 'STATE CUSTOM'),
        ('预设或从车库排对手', '自定义竞赛里，你用默认对手马上开，还是从车库挑车排一场？',
         [('用默认，今晚想赶紧有一场完整的赛果', 'pace_flexible'), ('自己排，想看几个平时不会同场的车型在一起', 'creative_edit_trial')], 'CUSTOM STATE'),
        ('换赛道或留旧配置', '自定义竞赛存了一套喜欢的配置。你在原赛道再用一场，还是读出来、再给新赛道选天气和时间？',
         [('原赛道再来，想看上次跑出的结果能不能重现', 'f'), ('读到新场，想看看同一组对手遇上新背景会怎样', 'creative_edit_trial')], 'CUSTOM'),
    ]),
    ('歌曲时间留给哪次体验', '音乐拉力真实按检查点、节拍和距离进行。', [
        ('熟歌距离或没试过的曲子', '音乐拉力赛只够再玩一首。你重跑熟歌刷距离，还是点一首还没试过的？',
         [('重跑熟歌，想看看自己能把原记录推多远', 'f'), ('换新歌，想知道另一种节奏跑起来是什么感觉', 'i')], 'MUSIC'),
        ('先留意节拍还是目标距离', '音乐拉力赛进入最后一段。你习惯先看剩余节拍，还是看离下一档距离还有多远？',
         [('先看节拍，想知道还能听多久', 'management_status_review'), ('先看距离，想知道这次有没有走得比之前远', 'game_recording')], 'MUSIC'),
        ('音乐回放或普通镜头', '比赛结束。你想用音乐回放看自动剪出来的画面，还是开普通回放找刚才的一段？',
         [('看音乐回放，喜欢镜头跟着曲子变', 'a'), ('看普通回放，想回到自己刚才没看清的地方', 'navigation_information_review')], 'PHOTO STATE'),
    ]),
    ('把车看成一张什么样的图', '风景、竞赛照片、车库涂装选择均为共通。', [
        ('风景摆车或回放抓图', '刚弄好一辆车。你去风景找地方拍一张，还是带它跑一场后从回放抓照片？',
         [('去风景，想找一个刚好和它配得上的背景', 'a'), ('回放抓图，想把这辆车真正在游戏里出场的一幕留下', 'game_recording')], 'PHOTO STATE'),
        ('保留车身颜色或添贴花', 'GT Auto 打开一辆刚到手的车。你保留原色，还是用涂装编辑器添一组贴花？',
         [('保留原色，想记住这辆车第一眼的样子', 'a'), ('加贴花，想把它做成在车库能立刻认出的那辆', 'creative_edit_trial')], 'ART STATE'),
        ('调整景深或换停车位置', '风景照片里车和背景挤在一起。你先调相机效果，还是把车挪到画面另一边？',
         [('改相机，想试同一个构图能不能变清楚', 'creative_edit_trial'), ('换位置，想把那片场景也一起拍进来', 'a')], 'PHOTO STATE'),
    ]),
    ('和朋友的双人这一局', '只用 PS4 和 PS5 共通本地双人分屏功能。', [
        ('租用车或车库收藏', '本地分屏选车。你用两边都能选的租用车，还是从自己的收藏里挑？',
         [('租用车，想和朋友一起从现成名单挑', 'b'), ('收藏车，想让对方看看我一直留着的那辆', 'r')], 'LOCAL'),
        ('熟悉布局或换个走法', '朋友选好了车。你们留同一赛道的熟悉布局，还是换个两人没选过的布局？',
         [('留熟布局，想看看这次谁比上次更顺', 'game_recording'), ('换新布局，喜欢和朋友一起猜接着会看到什么', 'o')], 'LOCAL'),
        ('一圈短场或多一段时间', '本地分屏还能改圈数。今晚你们打一圈就分结果，还是留多圈慢慢玩？',
         [('一圈，两人都想轻松开一场', 'pace_flexible'), ('多跑几圈，想看看我们从开局到后来有没有变化', 'b')], 'LOCAL'),
    ]),
    ('想用时间跑哪一项', '实际存在的房车赛与赛后查看。', [
        ('东京与撒丁岛的现有赛事', '东京高速公路的房车赛 600 和撒丁岛 A 的 800 都开了。你今晚选哪场？',
         [('东京 600，想回到已经熟悉的赛事', 't'), ('撒丁岛 800，想看看另一份规格和赛场是怎样搭的', 'i')], 'WTC'),
        ('勒芒的这一场与先看完整路线', '勒芒房车赛 700 已开。你直接进这一场，还是先看看勒芒的赛道布局再来？',
         [('直接进赛事，想先有一场完整的体验', 't'), ('先看布局，希望知道场地一圈分成几段', 'navigation_information_review')], 'WTC MAP STATE'),
        ('自定义雨后赛果或开新场', '自己的雨天竞赛结束了。你先看回放确认赛场画面，还是去世界赛道点另一条？',
         [('看回放，想记住这场什么时候变了样', 'game_recording'), ('去选新场，今天还想看看别的赛道背景', 'w')], 'STATE PHOTO'),
    ]),
    ('这套车库最留什么', '回顾咖啡厅、收藏和汽车史。', [
        ('第一台车或一整页收藏', '回想车库，你最先想起第一辆二手车，还是第一次真正收齐菜单书的一组车？',
         [('第一辆，后来换了许多但最熟悉还是它', 'r'), ('一组车，翻完最后一格才意识到我收了这么久', 'c')], 'MAP RECORD BOOKS'),
        ('会听完的品牌故事或自己跑过', '后来提起一款车，你更记得在品牌博物馆读的历史，还是开它后留下的比赛画面？',
         [('博物馆，喜欢知道这个型号为什么会出现', 's'), ('比赛画面，自己跑过比记车型年份容易想起来', 'game_recording')], 'EXTRA PHOTO'),
        ('看完菜单书或先爱上一款', '有一页咖啡厅收藏已经完成。你记得那三辆车放在一起的样子，还是最合你眼缘的那一辆？',
         [('三辆在一起，后来才有机会把这么像的车都摆到一块', 'c'), ('那一辆，我后来还专门换地点给它拍了照', 'a')], 'BOOKS MAP PHOTO'),
    ]),
    ('哪些成绩最像自己的', '回看驾照成绩、分段以及音乐里程。', [
        ('驾照的铜转金或一段听完', '你印象更深的是某项驾照终于拿金，还是音乐拉力赛第一次把整首听完？',
         [('驾照金牌，记得自己回来试了好几趟', 't'), ('音乐跑完，歌和路恰好一起到了结尾', 'a')], 'LICENCE MUSIC'),
        ('同一条赛道的个人进度', '在赛道体验里，你更想留下整圈成绩，还是那个以前总要重来的区段？',
         [('整圈成绩，几段终于能接着走下来', 'game_recording'), ('那个区段，记得是哪次突然找到了手感', 't')], 'LICENCE STATE'),
        ('本地分屏比分与个人成绩', '玩了几次以后，你更愿意保留和朋友同屏那次的结果，还是自己在音乐拉力赛的距离纪录？',
         [('留分屏结果，当时我们后来还聊了哪边差一点', 'o'), ('留距离纪录，想记一下后来跑得比自己以前远了', 'game_recording')], 'LOCAL MUSIC'),
    ]),
    ('最想留下哪张照片', '视觉取舍以真实的展厅和风景可见项目为准。', [
        ('压线瞬间还是停在风景里', '给 GT7 留一张图，你选比赛终点刚过线的那一帧，还是风景里慢慢摆好的一张？',
         [('过线的那一帧，一看就知道是自己跑过的', 'game_recording'), ('摆好的那张，喜欢那时我用这个车配了这个地方', 'a')], 'PHOTO STATE'),
        ('涂装还是摄影地点', '翻旧图时你先认出自己的涂装，还是一眼认出当时用风景菜单选了什么地点？',
         [('先认涂装，那个颜色和贴花是我来回配出的', 'creative_edit_trial'), ('先认地点，觉得车能不能摆对全看那一段背景', 'a')], 'ART PHOTO'),
        ('保留原色或重新做的车', '哪辆更愿意留在你的收藏截图里？保持老款原色的车，还是一辆自己换样式的车？',
         [('原色车，我想留住它让我最先看上的那一面', 'r'), ('自己改的，一看就记得我那会儿想做成什么样', 'creative_edit_trial')], 'ART PHOTO STATE'),
    ]),
    ('回看时还是比赛时', '在实际本地、自定义与游戏回放经验之间回顾。', [
        ('音乐切镜与画面本身', '比赛过后真正留在你脑子里的，是音乐回放自动切镜的那一段，还是原先比赛时的画面？',
         [('音乐回放，画面和音乐终于搭上的感觉留住了', 'a'), ('原先画面，还是记得自己当时一路看到了什么', 'r')], 'PHOTO STATE'),
        ('天气条件变了与排不同的车', '自定义竞赛玩久了，你会先想起同一赛道换成另一种天气，还是自己排出很少同场的那几辆车？',
         [('换天气，原来同一张图也能让我认不出来', 'i'), ('排车辆，那一局是我亲手把几种车放一起', 'creative_edit_trial')], 'STATE CUSTOM'),
        ('本地一起选车与赛后谈一段', '跟朋友同屏玩过一场。你记得更多的是开局前一起在菜单挑车，还是结束后一起聊到某一圈？',
         [('一起挑车，看对方最后会选谁有点意思', 'b'), ('说起那一圈，因为两个人记得的地方不一样', 'o')], 'LOCAL'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'GT7PS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'GT7_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=opt, signal=SIGNALS.get(sig, sig))
                     for i, (opt, sig) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary='按本人在 PS4 或 PS5 基础本体已体验的栏目和内容回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id='granturismo7ps', title='GT赛车7（跑车浪漫旅 7）', game_ids=['gran-turismo-7'],
    scope='PlayStation 4 / PlayStation 5 正式本体共用的咖啡厅、驾照、单人竞赛、拍照与本地双人。',
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        '开发商及 PlayStation 香港简中写跑车浪漫旅 7，港台繁中用跑車浪漫旅 7，保留旧目录 GT赛车7 和 Gran Turismo 7 作为搜索词。',
        '大部分单人内容和进度也需连接服务；题面采用实际经历，不依赖线上对手、分区队列、DLC 或 PS5 专属 Sophy/VR。',
        '每次 12 道本体题各有两个独立替换，另有 4 道通用，最多 2 道补问。',
    ],
    modes=[dict(id='default', label='GT赛车7 · PlayStation 本体', initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
