"""Dedicated questionnaire for the standard PC edition of BLEACH Rebirth of Souls."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/1689620/BLEACH_Rebirth_of_Souls/?l=schinese'
BN = 'https://bleach-ros.bn-ent.net'
PC = 'https://steamcommunity.com/sharedfiles/filedetails/?id=3537252799'
ROSTER = 'https://en.bandainamcoent.eu/bleach-rebirth-of-souls-character-roster'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'BLEACHROS_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam · BLEACH 魂魄觉醒标准版', STEAM,
           'Windows 正式版支持简中、繁中界面字幕和本地对战，主线从代理死神篇到破面篇并含原创秘密故事。',
           '本体题不加入千年血战篇一护、卯之花烈、兵主部或友哈巴赫，也不使用付费服装与道具组合。', 'official_store'),
    source('CN', '万代南梦宫简中 · 名称和 PC 发行',
           'https://www.bandainamcoent.asia/tw-sc/news/20240927-01',
           '简中官宣采用 BLEACH 魂魄觉醒，列 Steam 和离线 1–2 名玩家。亚洲发行日为 2025-03-21。',
           'Steam 按时区常显示 3 月 20 日；无须依赖外部服装预约。', 'official_product'),
    source('STORY', '万代南梦宫 · 主线、秘密故事和第三章日常', f'{BN}/feature/story/',
           '秘密故事由个人视角展开。第三章另有恋次行动和恐怖游戏大会等日常插曲，可单独选择。',
           '日常插曲属于 MAIN STORY 第三章，不当成 SECRET STORY 或外部动画。'),
    source('ROUTE', '玩家亲玩记录 · 尸魂界、虚圈、空座町章节节点',
           'https://www.speedrun.com/Bleach_Rebirth_of_Souls/guides/ar1bg',
           '原版路线图有各角色的故事与对局节点。尸魂界中茶渡和雨龙路线有可同时选择的节点；虚圈视角可切入露琪亚与恋次。',
           '只问可见的开放节点，不使用略过条件、速度路线或外部规则。', 'firsthand'),
    source('PC', 'Windows 亲玩录像 · 教学、故事条件、称号与店铺', PC,
           '从 00:39:00 展示三个秘密故事阵营；随后有第一章相遇、额外条件结算、装备、强化、浦原商店、证件及词条。',
           '只问预设游戏 UI 与实际游玩，并以拥有标准版即可获得的内容为准。', 'firsthand'),
    source('EXTRA', 'Steam 亲玩者 · 秘密任务条件提示',
           'https://steamcommunity.com/app/1689620/discussions/0/590685251875903647/',
           'Windows 玩家演示主线节点可以逐个查看额外目标，有些只通过对应人物的秘密故事才能解除。',
           '不讲成就异常重现，也不保证补任意目标都会解锁别的角色。', 'firsthand'),
    source('TUTORIAL', '万代南梦宫 · 夜一的对战指南与分项挑战', f'{BN}/feature/tutorial/',
           '游戏教程可跟夜一学基础，也可选分项 Challenge；Windows 录像显示觉醒一护、雨龙的觉醒应用、恋次的再觉醒相关条目。',
           '只问教学菜单与画面偏好，无现实格斗或按键招式组合。'),
    source('OFFLINE', '万代南梦宫 · 练习、离线对战和任务', f'{BN}/feature/offline/',
           'Training 可配置环境，Versus 可离线与 CPU 或本地同屏玩家对战，Mission 有按等级划分的连续挑战。',
           '单机与本地双人范围内，排名服务器及线上大厅不进入题面。'),
    source('HUD', '万代南梦宫 · 灵子、魂魄、觉醒状态栏', f'{BN}/feature/battle/system.php',
           '角色有灵子条与多个魂魄计数；满足条件会显示觉醒，逆转表有白、黄、蓝样式。',
           '只问识别界面及虚构演出，不给出输出伤害最优策略或连招。'),
    source('SHOP', '万代南梦宫 · 游戏点数、魄晶石与魂魄证明书', f'{BN}/feature/store/',
           '浦原商店用游玩所得点数兑换魄晶石或证件装饰；故事与任务可增加等级和可得物品。',
           '仅用游戏积分，区别付费套组和售卖条目。'),
    source('ACH', 'Steam · 原版魄晶石类别与称号', 'https://steamcommunity.com/achievements/1689620',
           '正式 PC 有攻势、防势、灵压、特殊四类魄晶石的游戏成就与玩家等级相关条目。',
           '不把额外购买的几块特典石作为必要场景。', 'official_store'),
    source('CAST', '万代南梦宫欧美 · 本体角色阵容', ROSTER,
           'PC 本体登场含一护、露琪亚、石田雨龙、茶渡泰虎、夜一、恋次、白哉和虚圈角色。',
           '这里不使用后加人物；只问本人已经选过的基本形象。', 'official_product'),
    source('MOVIE', '万代南梦宫 · 本体角色动画与片头', f'{BN}/movie/',
           '官方本体片段涵盖一护卍解、白哉、浦原和不同故事开场；官方目录也单列付费角色预告。',
           '明确只问原版角色和本体画面，不填充额外皮肤，不涉及实物操作。', 'official_product'),
    source('HUECO', '万代南梦宫 · 虚圈角色与乌尔奇奥拉二段归刃',
           'https://en.bandainamcoent.eu/bleach-rebirth-of-souls-hueco-mundo',
           '虚圈本体角色包括乌尔奇奥拉、葛力姆乔和蓝染；乌尔奇奥拉具有二段归刃动画。',
           '只描述剧中角色形象和游戏场景，无现实动作教练。', 'official_product'),
    source('SCENES', '正式版实录 · 空座町、虚夜宫与场地清单', 'https://www.youtube.com/watch?v=Ih9UBbAKDo8',
           '原版选场视频列出空座町石田诊所训练区、虚夜宫、双殛地下空间等；装饰内容中另有 DLC。',
           '只用可在 PC 标准版选到的本体地图，不把付费外观或模组算进去。', 'firsthand'),
    source('VERSUS', '万代南梦宫 · 1.10 对战时间设置',
           'https://www.bandainamcoent.com/news/bleach-rebirth-of-souls-version-1-10-updates',
           '1.10 更新把 Versus 默认计时调为 300 秒；官方仍将 PC 离线对战列为独立模式。',
           '不要求有特定时长可选，题面用玩家亲试过的计时和游戏菜单。'),
    source('AUDIO', '万代南梦宫 · 本体英日语音与中文字幕',
           'https://en.bandainamcoent.eu/bleach/news/bleach-rebirth-of-souls-everything-you-need-know',
           '本体提供英语和日语语音，简繁中可作界面和字幕。',
           '只问真实语音偏好，不默认中文配音或动画原声替换。', 'official_product'),
]


GROUPS = [
    ('主线图先点哪个节点', '用本体确切的章节与多角色路径，问推进、回看及好奇。', [
        ('雨龙和茶渡的两条路', '尸魂界篇的雨龙和茶渡节点都开了。你想先跟谁走？',
         [('雨龙，想看他和一护分开后遇到了什么', 'i'), ('茶渡，想先把一直跟着主角身边的人看清楚', 'r')], 'ROUTE STORY'),
        ('开场的露琪亚和下一场剧情', '代理死神篇刚看过一护遇见露琪亚。你直接点下一段，还是回这一格再听一遍？',
         [('点下一段，想先知道他刚得到力量后会怎么过日子', 'i'), ('回听一遍，会留意露琪亚当时怎么跟他说话', 'r')], 'PC STORY'),
        ('虚圈的露琪亚与恋次', '虚圈里露琪亚和恋次的路线都可玩。你先跟谁，等会儿再回头补另一边？',
         [('跟露琪亚，我一直好奇她离开队伍后的经历', 'r'), ('跟恋次，想先看看这条没走过的节点会接到哪', 'i')], 'ROUTE STORY'),
    ]),
    ('秘密故事和日常选哪边', '主线第三章日常与原创秘密故事菜单均是真实分项。', [
        ('三阵营要先看哪块', '秘密故事的现世、尸魂界、虚圈都出现了。今天只翻一个栏目，你先看哪个？',
         [('现世，想补熟面孔平时在做什么', 'r'), ('尸魂界，想看各队角色的故事怎样相连', 'navigation_information_review'), ('虚圈，想从平时少跟的角色视角看一段', 'i')], 'STORY PC'),
        ('恋次插曲和恐怖游戏会', '第三章有恋次的日常插曲，还有恐怖游戏大会。只能看一段，你会选哪个？',
         [('看恋次，想知道他在正事之外怎么说话', 'r'), ('看游戏大会，好奇这几个人坐到一起会是什么样', 'i')], 'STORY'),
        ('先解锁对应角色或继续', '主线节点显示有封印的秘密任务。你先去看对应角色的故事，还是继续已经开的主线？',
         [('先找角色故事，想弄清这格为什么锁着', 'navigation_information_review'), ('接着走主线，想先让正在看的章节走完', 'f')], 'EXTRA STORY'),
    ]),
    ('补条件还是尝试另一种任务', '围绕实际存在的主线额外目标和离线连续任务。', [
        ('漏一项追加条件和新章节', '一场剧情已经过了，结算还有一项额外条件没完成。你回去补，还是接下一格？',
         [('补条件，想看看过去后这格还会添些什么', 'i'), ('接下一格，想先跟着正在看的故事走', 'f')], 'PC EXTRA'),
        ('任务一星复跑与开二星', '离线任务一星已经过了，二星也亮了。你重跑熟的那一组，还是开二星看新名单？',
         [('重跑一星，想看看有没有比上趟更顺', 'game_recording'), ('开二星，想知道不同难度会排什么人出来', 'i')], 'OFFLINE ROUTE'),
        ('看新道具或继续下一局', '任务结算后新开了商店条目。你先去看有哪些可换的东西，还是再跑一组任务？',
         [('先去店里，想看看证件页和魄晶石页添了什么', 'management_status_review'), ('再跑一组，想趁手感还在继续试', 't')], 'SHOP OFFLINE'),
    ]),
    ('教学是从头跟还是挑一课', '按实装夜一教程与原版的分项角色演示选择。', [
        ('夜一完整指南与单点觉醒课程', '打开教学。你先跟夜一走完整个入门，还是直接点一护的觉醒分项？',
         [('跟夜一，从头看比较能认清屏幕都在提示什么', 'navigation_information_review'), ('点觉醒，想先把一直没看明白的这一项试出来', 't')], 'TUTORIAL PC'),
        ('雨龙两段应用或回故事认识他', '刚看到高级教学有雨龙的两段觉醒应用。你先按顺序看完，还是回主线认识这个角色？',
         [('看完两段，想把演示画面里的变化一块看清', 'navigation_information_review'), ('回主线，我想先知道他为什么做那些事', 'r')], 'PC TUTORIAL CAST'),
        ('恋次特殊觉醒课或自由练习', '接着看恋次的特殊觉醒课，或直接去训练房试他的界面。你先选哪边？',
         [('继续看课，想先看菜单会给哪些提醒', 'navigation_information_review'), ('去训练房，想自己反复看看画面怎么变化', 't')], 'PC TUTORIAL OFFLINE'),
    ]),
    ('开局想在哪个画面', '选择正式版的实际场地和初始形象，评价熟悉与新鲜感。', [
        ('石田诊所训练地和虚夜宫', '离线选场，石田诊所的训练地和虚夜宫都在列表里。你想先去哪里？',
         [('选石田诊所，想在看得清站位的地方打一局', 'navigation_information_review'), ('选虚夜宫，想再看白色建筑和暗背景', 'a')], 'SCENES HUECO OFFLINE'),
        ('换同一人的卍解造型或换露琪亚', '下一局本体角色选谁？一护的卍解版本，还是上一局没选到的露琪亚？',
         [('选卍解一护，想看看同一人物换形态后的画面', 'a'), ('选露琪亚，想试一个一直很少用的人', 'i')], 'CAST MOVIE'),
        ('双殛地下或平时较少选的虚圈场', '双殛地下场景已经熟了。你照旧选它，还是把这局留给虚圈那张少去的图？',
         [('留双殛地下，想用熟画面看这一把角色的变化', 't'), ('去虚圈，今天想换个没看全的背景', 'i')], 'SCENES OFFLINE'),
    ]),
    ('游戏积分先放在哪', '浦原商店实际物件和查看界面的取舍。', [
        ('魄晶石和证件样式', '浦原商店里，手上点数只够挑一样。你先换魄晶石，还是换魂魄证明书的样式？',
         [('换魄晶石，想在允许装备的模式里看看差别', 'creative_edit_trial'), ('换证件样式，想先把自己的那张配好', 'a')], 'SHOP PC'),
        ('角色头像和证件称号', '有一张角色头像和一个称号没换。证件只打算先改一处，你想先改哪个？',
         [('先换头像，想一眼看见自己选的角色', 'a'), ('先换称号，想把这段经历留在证件里', 'game_recording')], 'PC SHOP'),
        ('花点数或看故事后新开的名单', '商店能换一个贴纸，玩家等级也快到下一档。你现在换，还是先留点数看看下一档？',
         [('现在换，想马上把已有的证件搭起来', 'creative_edit_trial'), ('留点数，想多比较几页选项后再决定', 'f')], 'SHOP PC'),
    ]),
    ('魄晶石栏先看哪类', '只用四类魄晶石与游戏量表对照，选择不涉及操作优化。', [
        ('防势与灵压详情', '结算带回一件防势和一件灵压魄晶石。你先看哪项？',
         [('看防势，想弄清这类物件在菜单里记着什么', 'management_status_review'), ('看灵压，想知道以前少选的这一栏怎么说明', 'i')], 'ACH PC'),
        ('自己的装备还是看类别提示', '训练前发现魄晶石还有一格没看。你用原来的组合进房，还是先读特殊类别的说明？',
         [('用原组合，想把熟悉的画面再看顺些', 't'), ('读新说明，先明白这一类和前几页差在哪', 'navigation_information_review')], 'ACH SHOP OFFLINE'),
        ('新石试用和原设定比较', '装备栏换了一块魄晶石。你进允许装备的对战试一局，还是先回原配置留个对照？',
         [('直接试，想看到改动之后画面实际怎样', 'creative_edit_trial'), ('先回原配置，想记清原来的感觉才好比较', 'game_recording')], 'OFFLINE PC SHOP'),
    ]),
    ('离线这一局怎么开', '保留本机单人入口，替换为和朋友真实可玩的选择。', [
        ('CPU 熟人还是去训练看会变的提示', '进离线菜单只玩一把。你用熟悉的露琪亚和 CPU 打一局，还是去训练看一护觉醒的提示？',
         [('用露琪亚打一局，想把熟角色的节奏找回来', 't'), ('去训练，想看清觉醒前后画面哪儿换了', 'navigation_information_review')], 'OFFLINE CAST HUD'),
        ('本地两个人选角色还是换场', '本地和朋友打完一局。你想留在同一张图各换一个人，还是保留两人换到虚夜宫？',
         [('各换一人，想看看他会选谁来试', 'r'), ('只换地图，想看看同两个人站在另一处什么样', 'a')], 'OFFLINE SCENES'),
        ('本地与朋友商量看不看计时', '本地开局前看着默认计时。你先和朋友说这局想慢慢试新角色，还是照常开局看结束时间？',
         [('先说想慢慢试，让两人都能多看一会儿自己的角色', 'r'), ('照常开局，我想用完整一局把节奏接好', 't')], 'VERSUS OFFLINE'),
    ]),
    ('最先记起哪段故事', '回想已出现在 PC 剧情的场景，与角色关系和路线上最看重的地方。', [
        ('露琪亚遇一护和双殛场景', '一护第一次遇见露琪亚，和尸魂界双殛那一段，哪幕先浮上来？',
         [('第一次见面，喜欢当时两个人还不了解彼此', 'r'), ('双殛，记得到了那里故事的气氛忽然变了', 'a')], 'STORY PC ROUTE'),
        ('虚圈救人和最终空座町', '回看主线，你更想重温虚圈一路寻人，还是空座町篇最后见蓝染？',
         [('虚圈，几个角色走散又汇合的过程更吸引我', 'r'), ('蓝染，想再看剧情线收到最后的那一下', 'f')], 'ROUTE STORY HUECO'),
        ('秘密故事前史或第三章日常', '听懂了某个角色的过去，和看懂第三章的日常玩笑，哪种更像你会记住的这款游戏？',
         [('角色过去，喜欢原来一句话可以这样理解', 'r'), ('日常玩笑，没想到他们闲下来会是那副样子', 'i')], 'STORY'),
    ]),
    ('哪个觉醒画面一下认得', '回忆动画角色状态，与角色图形和表现形式相连。', [
        ('一护卍解和乌尔奇奥拉二段', '只截一张原版觉醒画面，你会留一护卍解，还是乌尔奇奥拉的二段归刃？',
         [('一护卍解，记得光影换下去那一刻很利落', 'a'), ('二段归刃，最记得画面里突然多出的黑翼', 'i')], 'MOVIE HUECO'),
        ('白哉花瓣和露琪亚出场', '只凭一眼角色表现，你先认出白哉的花瓣，还是露琪亚的出场？',
         [('白哉，铺开的花瓣让我立刻知道是谁', 'a'), ('露琪亚，看到她我会想起开头跟一护的对话', 'r')], 'CAST MOVIE STORY'),
        ('变过的界面和角色特写', '觉醒之后你最记得的是角色的特写，还是屏幕上亮起的状态提示？',
         [('角色特写，记得那一小段像单独的动画镜头', 'a'), ('状态提示，终于看明白游戏什么时候变了', 'navigation_information_review')], 'MOVIE HUD'),
    ]),
    ('接上哪种声画更容易入戏', '用配音语言、选场背景与真实角色场景回顾体验。', [
        ('日语配音和中文字幕读法', '刚开始玩时，更让你想继续看的是日语语音听着熟，还是中文字幕一眼能读懂？',
         [('日语语音，有几个人一开口就认出来', 'a'), ('中文字幕，想跟清不同角色说的话接到哪里', 'navigation_information_review')], 'AUDIO PC'),
        ('空座町或虚夜宫的空间', '给朋友看一张能认出这作的背景，你挑空座町的训练地，还是虚夜宫外的亮白建筑？',
         [('空座町，喜欢像熟悉街区里多出一处空间的感觉', 'a'), ('虚夜宫，喜欢看画面一下变到另一个世界', 'i')], 'SCENES HUECO'),
        ('剧情片头和训练菜单', '重开游戏，真正把你带回那段体验的是剧情的片头，还是夜一教程的开场？',
         [('剧情片头，看到熟面孔出现就想把故事接下去', 'a'), ('夜一开场，喜欢像有人领着我认那个菜单', 'r')], 'MOVIE TUTORIAL'),
    ]),
    ('最愿意留下哪项自己的记录', '用已解锁条件、证件和魄晶石记录询问实际选择。', [
        ('新的证件称号与多开一条故事', '哪件更想留一张图？拿到自己想要的证件称号，还是补完一项条件后多开了一段故事？',
         [('证件称号，想给这次自己玩到的进度留个记号', 'game_recording'), ('多开一段，想留住原来没听见的那个人的视角', 'r')], 'PC SHOP EXTRA'),
        ('完成任务整组或教程小项', '离线任务第一次走完整组，和原本看不懂的觉醒教程终于学会。你更记得哪次？',
         [('任务整组，想起这次开始就打算走到最后', 'f'), ('觉醒教程，记得哪一次突然看懂了提示', 'navigation_information_review')], 'OFFLINE TUTORIAL HUD'),
        ('配置配过了和本地终于认出角色', '留下一个这作的记忆，你选自己搭成喜欢的证件，还是朋友在本地喊出你常玩的角色？',
         [('自己搭的证件，想起几样东西拼在一张里挺顺眼', 'creative_edit_trial'), ('朋友认出角色，喜欢两个人一起打久了就都认得', 'b')], 'SHOP PC OFFLINE'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BLEACHROSPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'BLEACHROS_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='以本人玩过的 Windows Steam《BLEACH 魂魄觉醒》标准版情境为准。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='bleachrebirthofsoulspc', title='BLEACH 魂魄觉醒', game_ids=['steam-1689620'],
              scope='Steam Windows 本体主线、秘密故事、第三章日常、教程、装备、标准阵容的画面和本地。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 官方简中名 BLEACH 魂魄觉醒，保留 BLEACH Rebirth of Souls、死神 魂魄觉醒等搜索。Steam 正式本体含简中界面和字幕。',
                               '三套故事入口、训练/挑战教程/离线任务分别核对；只取标准版已开放的角色、场景与商店项目。',
                               '每次 12 道专属和 4 道通用，最多再答两道；每个专属位置两种替换。'],
              modes=[dict(id='default', label='BLEACH 魂魄觉醒 · Steam PC 标准版', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
