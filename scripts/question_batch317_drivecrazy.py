"""Original questions for DriveCrazy on Windows Steam, release 1.3.2."""

from question_authoring import SIGNALS


def announcement(gid):
    return f'https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/{gid}'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'DRC_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 简中商店 · 正式本体和语言',
           'https://store.steampowered.com/app/1556010/DriveCrazy/?l=schinese',
           '官方简中商品名称 DriveCrazy 玩命狂飙；本体支持 Windows 单人、简中界面和简中字幕。',
           '采用正式版与公开补丁，不混用试玩版、主机版或外部模组。', 'official_store'),
    source('RALLY', '发行商公开页面 · 20XX 拉力赛和通关数据',
           'https://amata.games/en/game/drivecrazy/',
           '故事开端是一场小货车拉力赛；游戏按关推进，每个关有分数和完成时间。',
           '只读本局游戏成绩和时间，不依赖联网排行，不虚构字母评级。', 'official_product'),
    source('ART', '发行商资料 · 虚构街道与稻田',
           'https://amata.games/en/support/press-kit/drivecrazy/',
           '游戏场地混合日本稻田、道路、办公街区和科幻意象；正式版有拍照模式。',
           '只问画面和叙事偏好，不问现实环境中的危险操作。', 'publisher_press'),
    source('ONE', '开发者 1.0.0 · 剧情结尾、车斗物资与拍摄预设', announcement('1818752592122329'),
           '正式版完成故事，增加结尾影片、车斗装物资和 Nitro 照片预设；相机可停用动态视野。',
           '仅在允许加载的虚拟场景问车斗物资；不杜撰送货目标、数量、导航指示或奖励规则。'),
    source('CHOICE', '开发者 1.0.5 · 自由驾驶和模式菜单', announcement('1822556746158483'),
           '自由驾驶可调天气与时段；驾驶页可进故事和选关；10 关是 Harbor Town。',
           '正式 1.2.0 已改截图保存位置，当前以游戏资料库为准。'),
    source('TRUCK', '开发者 1.1.0 · 小货车外观与预设', announcement('1823825466499622'),
           '外观菜单能选饰品、隐藏车身或轮胎，能存车辆预设；第 7 关 Station、第 8 关 Festival、第 11 关 Abandoned Town、第 18 关 Shuto Expressway。',
           '只用当前已有饰品和本体虚拟外观设置，不教现实车辆改装。'),
    source('REPLAY', '开发者 1.2.0 · 回放与游戏资料库', announcement('1827626365754563'),
           '能录和看回放，资料库同时含游戏照片与已存回放；小货车自定义菜单能缩放预览。',
           '只问已经在本机保存的游戏资料。'),
    source('CAMERA', '开发者 1.2.4 · 回放机位与照片尺寸', announcement('1833334318573619'),
           '回放界面可切换机位；照片模式有多种尺寸和可显示游戏标志。',
           '不声称可编辑回放时间轴，不要求分享文件。'),
    source('LIBRARY', '开发者 1.2.5 · 照片全屏与左右翻页', announcement('1836506165547885'),
           '资料库里的照片可全屏、可隐藏界面、可左右切换；回放修复纸箱饰品显示。',
           '纸箱饰品与剧情车斗虚拟物资按各自的界面理解。'),
    source('GALLERY', '开发者 1.0.0 · 选关、影片缩略图和进度', announcement('1818752592122329'),
           '正式版有选关页面、独立影片页面、已看影片的缩略图，剧情致谢画面会存进度。',
           '题面只假定玩家已看过的片段或已开关卡。'),
    source('TAB', '开发者 1.0.4 · 照片设置标签和车载导航显示',
           'https://store.steampowered.com/news/posts/?enddate=1768291226&feed=steam_community_announcements',
           '正式版照片模式按标签切换、可设置游戏标志；车内有虚拟导航叠层。',
           '只问怎么看游戏界面，不写现实路线或实际驾驶指令。'),
    source('LANG', '开发者 1.3.0 · 简繁中文、视野和无障碍重置',
           'https://www.drive-crazy.tubezgames.com/en/',
           '1.3.0 添加简繁中文，调整剧情对话节奏和视野渲染；重置无障碍设定也会重置语言选项。',
           '旧规格栏只有日英，以同页新版本公告和新版 Steam 简中信息为准。'),
    source('ROUTE', '开发者 1.3.2 · 车站侧路和拉力赛倒数', announcement('1844115010503451'),
           '车站调整站台附近画面，让游戏侧路可辨；小货车拉力赛的倒数画面加了树，调整字幕显示时长。',
           '不引用试玩版看似可走、实际上不能用的停车场捷径。'),
]


GROUPS = [
    ('今天开故事还是直接挑关', '用同一入口的剧情、选关和自由驾驶给出真实取舍。', [
        ('回到车站或继续故事', '驾驶页能续剧情，也能选已过的车站关。今晚就玩一关，你会去哪？',
         [('回车站，想看看上次没留意的侧路', 'i'), ('继续剧情，想知道小货车这回到了哪儿', 'a')], 'CHOICE TRUCK ROUTE'),
        ('港口镇进剧情或自由驾驶', '港口镇已经能在自由驾驶里开。你想选关再拿一次成绩，还是进去看一趟海边？',
         [('选关，想和自己之前的通关表现对照', 't'), ('自由驾驶，想停下来多看几处海边布景', 'a')], 'CHOICE RALLY ART'),
        ('祭典旧图或继续初次通关', '第八关祭典已打完。再次打开游戏，你会选祭典重玩，还是接着进剧情的下一关？',
         [('重玩祭典，刚才还有些场景没细看', 'i'), ('进下一关，好奇后续会出现什么', 'a')], 'TRUCK CHOICE RALLY'),
    ]),
    ('选时间和天气', '自由驾驶中用已可改的环境设置做不同选择。', [
        ('港口镇选白天或傍晚', '自由驾驶选了港口镇。你会用白天看海边布置，还是设成傍晚看一回？',
         [('选白天，想先看清小镇都布置了什么', 'navigation_information_review'), ('选傍晚，想看看海面和街景换了光会怎样', 'a')], 'CHOICE ART'),
        ('废城保留天气或换一种', '来到废城的自由驾驶。你会保留熟悉的天气沿原路看看，还是换个天气从同一地点出发？',
         [('保留天气，这次想专心认上次错过的街角', 'p'), ('换天气，想知道一条熟路还能有多不同', 'creative_edit_trial')], 'CHOICE TRUCK'),
        ('车站自由驾驶只改一项', '在自由驾驶重回车站，你只想先动一项。是换时段，还是换天气？',
         [('换时段，想先看不同光线下的站台', 'a'), ('换天气，想看看同一场景还能多出什么变化', 'creative_edit_trial')], 'CHOICE TRUCK ROUTE'),
    ]),
    ('游戏侧路和场地信息', '明确同一虚拟地图中对路标、支路或画面的取舍。', [
        ('车站侧路或熟平台', '1.3.2 的车站侧路更显眼了。重玩时想先看看那边，还是先走之前记住的路线？',
         [('看侧路，这次终于能看清它通到哪儿', 'i'), ('走熟路，想拿这一轮和上回比一下', 'p')], 'ROUTE TRUCK'),
        ('高架关先查导航或先看已存回放', '首都高那关有一截路总认不出来。你会先看看车载导航显示，还是翻那一段已存回放？',
         [('看游戏导航，想进场时就能辨出方向', 'navigation_information_review'), ('翻回放，想确认漏看了哪一段', 'r')], 'TAB TRUCK REPLAY'),
        ('祭典熟画面或废城未留意角落', '自由驾驶里，祭典的景你已经熟了，废城还有几处没看过。你会挑哪关待上几分钟？',
         [('祭典，想留一张一直喜欢的场景', 'game_recording'), ('废城，想看以前没注意到的地方', 'i')], 'CHOICE TRUCK ART'),
    ]),
    ('小货车怎样留在画面里', '装载与外观预设的三种实际场景。', [
        ('先摆虚拟物资留影或继续这一关', '剧情里刚把物资装上车斗。你会先记录装好后的样子，还是直接继续这一关？',
         [('先留一张，想记住装好后的小货车', 'game_recording'), ('继续剧情，我更想看接下来要去哪儿', 'a')], 'ONE ART RALLY'),
        ('纸箱饰品或原有车样', '已有纸箱饰品可选，外观里还存着原来的车。今天开场会让它带纸箱，还是照之前的样子出发？',
         [('加纸箱，有点想看看小货车摆上它是什么样', 'creative_edit_trial'), ('用原来的车，那个轮廓看着就很熟', 'a')], 'TRUCK LIBRARY'),
        ('保存一套怪样子或换回常用车', '外观预览里，你试过隐藏车身或轮胎。你会把试出来的样子存套预设，还是换回常用配置？',
         [('存一套，偶尔还想用这个怪样子进游戏', 'creative_edit_trial'), ('换回来，想用一直顺眼的那套', 'p')], 'TRUCK REPLAY'),
    ]),
    ('结束画面先看哪项成绩', '使用实际软件结果中的成绩、计时和回放。', [
        ('拉力赛同时出了分和用时', '20XX 拉力赛结算了。你的分数比上回高，用时却更长。下次重玩，想先追哪项？',
         [('追分，想看看高分能再往上走多少', 't'), ('追用时，想试试能不能缩短这一轮', 'r')], 'RALLY'),
        ('港口镇用时没变', '港口镇重玩过，发现用时和旧成绩差不多。你会先看这轮回放，还是回选关页马上再开？',
         [('看回放，想知道两趟哪里不一样', 'r'), ('再开一回，趁现在还记得这一趟的感觉', 't')], 'RALLY CHOICE REPLAY'),
        ('过了车站后选下一件事', '车站这一轮到了终点。你会翻一下本关成绩，再决定下回补哪项，还是接着玩故事？',
         [('先查成绩，想知道这关最值得再试什么', 'management_status_review'), ('接着玩故事，想趁还记得情节往后看看', 'a')], 'CHOICE RALLY TRUCK'),
    ]),
    ('回放和影片挑哪一个', '区分快照、已存回放、影片库和软件机位。', [
        ('打开结尾影片或最早拉力赛回放', '结尾影片已看过，最早那场拉力赛也存了回放。现在想重温，你先开哪个？',
         [('结尾影片，想把这场冒险的收尾再看一遍', 'a'), ('拉力赛回放，想看看当时自己玩成了什么样', 'game_recording')], 'GALLERY RALLY REPLAY'),
        ('已存首都高回放先换机位吗', '打开首都高的已存回放。开看时你想试另一个机位，还是保留原机位看完那段？',
         [('换机位，好奇另一面能看到什么', 'creative_edit_trial'), ('看原机位，想照着当时看到的画面回想', 'game_recording')], 'CAMERA TRUCK REPLAY'),
        ('祭典回放或资料库照片', '祭典那一趟同时有照片和回放。只有一小会儿，你先点哪一个？',
         [('点照片，想仔细看当时留住的那一幕', 'a'), ('点回放，想把刚才整段过程看看', 'game_recording')], 'TRUCK REPLAY LIBRARY'),
    ]),
    ('把哪一种照片存进资料库', '在真实构图、照片效果和本游戏风景间取舍。', [
        ('默认照片和 Nitro 预设', '拍照模式里有 Nitro 预设。拍小货车第一张图，你想用它，还是先留张普通的？',
         [('用 Nitro，想试试游戏预设会把画面改成什么样', 'creative_edit_trial'), ('普通的，想先留住我在场里看到的那一幕', 'game_recording')], 'ONE ART'),
        ('车站照片要不要地名和布景入镜', '在车站拍小货车，照片可换尺寸。你会留宽一点拍进站台，还是选一个更紧的画面？',
         [('留宽些，想一眼看出这是哪一关', 'navigation_information_review'), ('构图紧些，想照片里先看到小车', 'a')], 'CAMERA ROUTE TRUCK'),
        ('港口照片是否留游戏标志', '港口镇的照片已经取好景。你会打开游戏标志一起留，还是让画面只剩车和背景？',
         [('留标志，想当成记得住的一张游戏纪念照', 'game_recording'), ('隐藏，想让光线和海边布景更显眼', 'a')], 'CAMERA TAB CHOICE'),
    ]),
    ('界面怎么更贴自己的玩法', '以正式 PC 版的画面和语种为选择，避免能力结论。', [
        ('动态视野要不要调', '登山那关画面变化太明显。下次你会关动态视野再试，还是先去熟悉的关对照一下？',
         [('先关掉，想换个更舒服的画面继续玩', 'pace_flexible'), ('对照熟关，想知道是不是这关变化特别多', 'r')], 'ONE LANG CHOICE'),
        ('中文补丁后先看故事或选关', '换成简中后，你会先翻一段看过的剧情字幕，还是先进选关页看看熟地图的名称？',
         [('看剧情，想知道以前没留意的几句在说什么', 'a'), ('看关名，想快点认出自己常重玩的图', 'navigation_information_review')], 'LANG STORE GALLERY'),
        ('照片全屏先翻页还是把界面藏起来', '资料库打开了一张照片，旁边还有同一关的几张。你会先隐藏界面看这一张，还是先左右翻着比？',
         [('藏界面，想留点时间看看这一帧的细节', 'a'), ('先翻页，想找出这次最喜欢的构图', 'r')], 'LIBRARY'),
    ]),
    ('开局和收尾哪一段记得更清楚', '用实际剧情片段、开局显示与个人观看动机回顾。', [
        ('20XX 第一回倒数或最后影片', '想起整段剧情，你先记得 20XX 拉力赛倒数时的样子，还是结尾影片？',
         [('拉力赛，第一次见那台小车就记住了', 'a'), ('结尾，想知道的事最后都有了个交代', 'f')], 'RALLY ROUTE GALLERY'),
        ('稻田与港口让你记住什么', '你还记得哪类地方更清楚，刚开场见过的稻田，还是后来港口镇的海边？',
         [('稻田，那时的场景和我预想的完全不一样', 'i'), ('港口，更想再看看海边那段的画面', 'a')], 'ART CHOICE RALLY'),
        ('看过的段落或亲手跑完一关', '以前重开《玩命狂飙》，你记得更清楚的是回影片页补看字幕，还是选一关亲手再跑完？',
         [('补看字幕，补上了之前没弄懂的故事', 'navigation_information_review'), ('重跑一关，自己再玩一遍才想得起来', 't')], 'LANG GALLERY CHOICE RALLY'),
    ]),
    ('图里想留下地点还是车', '基于玩家保存过的照片、回放和装扮来回顾。', [
        ('节庆画面与车斗物资', '你记得小货车装上物资的样子，也见过祭典。想留张图当回忆，觉得哪个更像自己这次玩的？',
         [('车斗，原来这次的小货车已经变了这么多', 'game_recording'), ('祭典，每次想起来都是那一整片景', 'a')], 'ONE TRUCK ART REPLAY'),
        ('外观编号与照片库', '你存过一套挺奇怪的货车外观，也拍过没改过的车。哪一个更愿意过段时间再打开看？',
         [('奇怪的外观，想记住我试出来的样子', 'creative_edit_trial'), ('原车照片，当时的场景让我更有印象', 'a')], 'TRUCK REPLAY LIBRARY'),
        ('港口两种时段的照片', '港口镇的日景和晚景都看过。哪种更让你想回自由驾驶，再拍一张放回资料库？',
         [('日景，喜欢看小车和港口的清楚轮廓', 'a'), ('晚景，想再试试灯光下还能怎么拍', 'creative_edit_trial')], 'CHOICE REPLAY LIBRARY'),
    ]),
    ('哪一种重玩让你更愿意继续', '回顾选关和自由驾驶以及成绩的取舍。', [
        ('侧路发现或熟路成绩', '重回车站时，哪件事更让你觉得这一趟没白玩，终于认出侧路，还是熟路用时更短？',
         [('认出侧路，原来旧关还有我没见过的地方', 'i'), ('用时更短，这下看出自己比上次有变化', 't')], 'ROUTE RALLY TRUCK'),
        ('废城无对白和剧情场面', '废城在自由驾驶里没有剧情对白。玩过两种版本，你更想重回安静的废城，还是接着听那段故事？',
         [('回安静那版，想一点点看街上的布置', 'a'), ('听故事，喜欢场面会随台词往前推进', 'f')], 'TRUCK CHOICE LANG'),
        ('20XX 赛成绩或照片给谁留下', '那场拉力赛的分数和照片都能自己记下来。过阵子再想起它，你更希望一眼找到哪一个？',
         [('分数，再玩时知道当初做到什么程度', 'management_status_review'), ('照片，画面更容易想起第一次见这游戏', 'game_recording')], 'RALLY REPLAY'),
    ]),
    ('回看之后更懂哪段', '用真实回放、关卡和照片功能回顾软件体验。', [
        ('首都高回放和游戏导航', '你看过首都高回放，也留意过车里的导航叠层。哪个更帮你想起那关的路线？',
         [('回放，从旁边多看一遍才想起漏了什么', 'r'), ('导航，跟着当时的画面记起来更快', 'navigation_information_review')], 'CAMERA TAB TRUCK'),
        ('回放与静图留下的讯息', '在资料库翻过照片也看过回放。回想车站那关，哪一种更容易让你想起当时在做什么？',
         [('照片，一张图就能把那处场景钉在记忆里', 'a'), ('回放，要看见前后连起来才想得起来', 'game_recording')], 'REPLAY LIBRARY TRUCK'),
        ('语言更新和自由驾驶哪个更愿再开', '你试过简中字幕，也用自由驾驶换过天气。回想这两次更新，哪一次更想让你重新开游戏？',
         [('简中，想看懂以前读不明白的剧情', 'navigation_information_review'), ('自由驾驶，好奇老关换个天气还能变多少', 'i')], 'LANG CHOICE'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DRCPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'DRC_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='只讨论本人玩过的正式 Windows 单人本体、虚拟关卡、菜单和已存游戏记录。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='drivecrazypc', title='DriveCrazy 玩命狂飙', game_ids=['steam-1556010'],
              scope='Steam Windows 正式单人本体及截至 1.3.2 的公开更新；限选关、自由驾驶、外观、虚拟物资、成绩和游戏影像。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 官方简中名称是 DriveCrazy 玩命狂飙；1.3.0 已上线简体和繁体中文界面与字幕。',
                               '1.0 正式版的车斗物资与 1.1 外观纸箱是两个功能，1.2 相册和回放按游戏资料库。',
                               '关卡有本局分数和完成时间。题包不使用未经核实的字母分级或要求在线排行榜。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='DriveCrazy 玩命狂飙 · Windows 单人', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
