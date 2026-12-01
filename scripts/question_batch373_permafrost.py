from question_authoring import SIGNALS, pack


PREFIX = 'PRMF'
NEWS = 'https://steamcommunity.com/app/2254990/allnews/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('PC', 'Toplitz Steam 简中《永冻纪元 - Permafrost》', 'https://store.steampowered.com/app/2254990/?l=schinese', 'official_store', '原生 Windows 单人、冰封世界、Rook、失联友人、狗背包与游戏建造。', '仅本体，不用另售指南、配乐或小说。'),
    reference('BUILD', 'Steam 公开 Windows 分支', 'https://steamdb.info/app/2254990/depots/', 'platform_metadata', '2026-11-27 公开构建 26977304。', '仅证实客户端。'),
    reference('LAUNCH', 'Toplitz 正式抢先体验发行与故事', 'https://www.toplitz-productions.com/news-2388/permafrost-early-access-for-the-frozen-apocalpyse-has-begun.html', 'publisher', 'Windows PC 公开版；Rook 从无线电听见老朋友 Icarus、狗伙伴、废墟。', '只问游戏故事和菜单。'),
    reference('P27', 'SpaceRocket Games 11月27日热修复', 'https://steamdb.info/patchnotes/26977304/', 'developer', '拍照模式、骨洞和游戏存档读档。', '对应本次公开 build。'),
    reference('NOV', 'SpaceRocket Games 第一内容更新与11月后续修复', NEWS, 'developer', 'Finn 塔快速旅行图纸、自建点总数提示、8套主题服装、地图、蓝图、位置提示和照片隐藏坐标。', '只使用已公开内容，不使用路线图。'),
    reference('RADIO', 'SpaceRocket Games 11月10日图纸与字幕更新', 'https://store.steampowered.com/news/app/2254990/view/680766470739723341', 'developer', '快速旅行配方、Icarus 的 House Camp 电台字幕、新游戏过场。', '按 26977304 可用内容。'),
    reference('HUD', 'Windows PC 正式版菜单和可玩界面实录', 'https://allthings.how/permafrost-default-key-bindings-for-keyboard-and-controller/', 'firsthand_gameplay', '任务追踪、日志、蓝图、背包、技能、无线电选项、拍照、图库和位置控制。', '不固定键位。'),
    reference('DOG', 'Windows PC 第一批任务和狗背包实录', 'https://allthings.how/permafrost-how-to-get-the-dog-in-bone-cave-for-the-dog-days-quest/', 'firsthand_gameplay', 'Horizon 的 Robyn、Dog Days 与骨洞、狗背包、新家进展。', '只用游戏内对话、标记、狗背包与纪念。'),
    reference('QUEST', '公开版任务档、House Camp 和地名实录', 'https://gametoolforge.com/permafrost/quests', 'firsthand_gameplay', 'Robyn、Anna、Brian、Finn 塔、修缮、分解台、寻找电台和录音。', '只问角色、故事与已经可追踪的栏位。'),
    reference('TRAVEL', '快速旅行菜单和自建点的当前规则实录', 'https://gametoolforge.com/permafrost/fast-travel', 'firsthand_gameplay', 'Horizon 和 House Camp 已有点位，Finn 塔快旅图纸、自建规则。', '不假定每个发现地点可作为旅行点。'),
    reference('VIDEO', 'Windows 公开版第一处基地、Radio Bench 与角色实机', 'https://www.youtube.com/watch?v=ZZFOsfhwiGQ', 'firsthand_gameplay', '任务、人物、游戏基地界面、无线电台与存档。', '仅取与本版本交叉的系统。'),
    reference('DEV', 'SpaceRocket Games 发布者介绍狗伙伴', 'https://www.reddit.com/r/IndieGaming/comments/1wywhis/in_3_days_people_will_finally_be_able_to_play_the/', 'developer', '狗的跟随、背包和作为叙事伙伴，是游戏内机制。', '不涉及现实照护或动物训练。'),
]


SLOTS = [
    ('听到电台后怎么走', '以 Rook 的已实装故事、菜单和任务日志出题。', [
        ('第一次在电台听见 Icarus 的声音，你会马上接着查他的线索，还是先看看 Rook 附近的人和地方？', 'LAUNCH PC QUEST',
         [('接着查，最想知道失联的老朋友怎么又有消息', 's'), ('先看看周围，想知道 Rook 现在是什么处境', 'w')]),
        ('听到去 House Camp 的电台信息后，你会先把同一条消息再听一遍，还是直接按任务标记走？', 'RADIO HUD QUEST',
         [('再听一遍，想确认他的语气和话里的细节', 'p'), ('按标记走，到了那边想看看新任务是什么', 'q')]),
        ('日志写着要去找 Finn 的塔。你会先追无线电，还是先把在 House Camp 接的另一件事做完？', 'QUEST NOV RADIO',
         [('先往塔去，最想知道新的通话会说什么', 's'), ('先做手头的事，不想把已经答应的忙搁着', 'q')]),
    ]),
    ('Horizon 进门先聊哪件事', 'Robyn、骨洞日志和村里任务的真实选择。', [
        ('Robyn 提到骨洞里的狗。你会先沿新标记去找它，还是把手上在 Horizon 的委托先交了？', 'DOG QUEST P27',
         [('先去找狗，这条支线让我更想马上去看', 'o'), ('先交手上这条，想按已经开始的顺序走', 'q')]),
        ('到 Horizon 看见 Robyn 的小屋和旁边的商人。你先进屋听她说，还是先看看商人有什么？', 'DOG QUEST VIDEO',
         [('进屋，想先知道镇上的人发生了什么', 's'), ('找商人，想知道下趟出门能带上什么新东西', 'c')]),
        ('在 Horizon 接了好几件事。你先在日志里追踪 Robyn 的委托，还是先打开地图看哪处地点没去过？', 'QUEST HUD NOV',
         [('设好追踪，想一件件把这批委托做过去', 'q'), ('先看没去过的地方，到了再挑做哪件', 'w')]),
    ]),
    ('狗过来后先给它什么位置', '仅使用游戏伙伴、库存和早期地图，无现实动物操作。', [
        ('跟狗一起出门时，两边背包都有空格。你会把收藏的杂物先交给它，还是自己留着好查？', 'DOG PC DEV',
         [('交给它，想腾出自己的背包装这趟要找的东西', 'y'), ('留在身上，找到的每样都想随时拿出来看', 'c')]),
        ('刚完成 Dog Days。你打算直接带狗沿主线走，还是先在熟悉的地方走一小圈看看它怎样跟着你？', 'DOG DEV QUEST',
         [('接主线，想和新伙伴一起到了下一站再认识', 'o'), ('先在熟地方走一圈，想知道它平时怎样跟着我', 'f')]),
        ('回基地后狗背包里还有物品。你会先打开它清点这一趟的收获，还是带狗先去接新的地方？', 'DOG PC VIDEO',
         [('先清点，想看今天一起带回了什么', 'c'), ('先接下一段，刚有伙伴就想看看更远的地图', 'w')]),
    ]),
    ('这次把哪处地方当家', '自由建造仅定位游戏内基地、工作台、任务修缮与布置。', [
        ('“新家”那段刚能建自己的地方。你先把常用的游戏工作台放好，还是先给想要的房间留位置？', 'DOG QUEST VIDEO',
         [('先放工作台，想让新家从第一趟回来就能用', 'y'), ('先想房间，住过几天还想保留这个样子', 'a')]),
        ('House Camp 还有墙待翻新。你会先跟着 Anna 把这处修回来，还是先回自己的游戏基地继续摆东西？', 'PC QUEST NOV',
         [('跟 Anna 做，想看看这个地方恢复后她会说什么', 'o'), ('先回自己的家，那里有一块一直想整理好', 'h')]),
        ('回家园后刚开了新的蓝图。你会先加一个原来没有的制作台，还是把常用的台和箱子重新摆一遍？', 'PC HUD VIDEO',
         [('添新台，想看看它有哪些新的制作项目', 'g'), ('重摆，常用东西以后一起拿比较省心', 'y')]),
    ]),
    ('快速旅行点开好后要怎么用', '现行 NPC 位置、可走旧路和新自建点各有独立取舍。', [
        ('Horizon 的旅行点已开。你这次会直接回 Robyn 那边，还是沿走过的路重看一遍？', 'TRAVEL QUEST NOV',
         [('直接回去，主要是想交今天做完的任务', 'q'), ('从旧路走，还想看看上次经过的地方', 'w')]),
        ('从 Finn 的塔拿到了自建旅行点蓝图。你会优先放家园旁，还是留给常去但离得远的地段？', 'NOV RADIO TRAVEL',
         [('放家园旁，大部分旅程都想从这里出发', 'h'), ('留给远处，想让以后去没看过的地方更方便', 'w')]),
        ('自建旅行点已经放满了。去新地方时，你会先走最近的固定点，还是从自己布置的点接过去？', 'NOV TRAVEL RADIO',
         [('从固定点走，想顺便认识和之前不同的路', 'w'), ('从自建点走，附近哪里有路心里更有数', 'h')]),
    ]),
    ('拍照和记路怎么选', '照片模式、图库、位置标记分别成为游戏内选择。', [
        ('从树林走进冰封的城市，眼前刚好有一片开阔景。你会开拍照模式，还是先去街边转转？', 'PC P27 HUD',
         [('开拍照模式，想存下从树林进城的那一幕', 'a'), ('先去街边，第一次来更想看看下一处有什么', 'w')]),
        ('拍照模式能隐藏坐标。做这张图时，你要留坐标，还是关掉只留雪地和屋子？', 'NOV P27 HUD',
         [('留，可以用图认出这一路走到了哪里', 'y'), ('关掉，只想留下当时看见的景色', 'a')]),
        ('回来翻拍照图库，看到一张曾路过的营地照。下一趟你会重访那里，还是沿未走的方向继续？', 'HUD PC QUEST',
         [('重访，记得那个营地有一角还想再看看', 'h'), ('继续走，想把下一张照片拍在没到的地点', 'w')]),
    ]),
    ('新衣服和物件先留哪样', '实装角色服装、工具台分类和已开放蓝图的取舍。', [
        ('刚看见 Robyn 风格和 Anna 风格的两套服装。你会先收常碰见的那一套，还是挑更合 Rook 的？', 'NOV PC QUEST',
         [('收常见那套，换上就能想起那个地方和人', 'o'), ('挑合 Rook 的，想让他看起来像我心里的样子', 'r')]),
        ('House Camp 的分解台已经能用。你会把闲置物先放进去，还是给早期捡来、记得出处的物件留个箱子？', 'QUEST PC VIDEO',
         [('先分解，想腾出格子留给接下来的项目', 'y'), ('留箱子，这些东西是那段开局留下来的', 'c')]),
        ('新蓝图刚进列表，旁边也有已制作过的旧项目。你先试一个新的，还是先把常用物件补齐？', 'HUD NOV VIDEO',
         [('先试新的，想看它放到家里能有什么作用', 'i'), ('先补手头常用的，早点把原先的安排做完', 'q')]),
    ]),
    ('支线和记录一起出现', '选择已实装的人物故事、录音与任务跟踪方式。', [
        ('听到关于 Brian 的线索时，House Camp 还有事要交。你会先追他的去向，还是先和营地里的人聊完？', 'QUEST RADIO NOV',
         [('先找 Brian，这个人的故事才刚露出来', 's'), ('先聊完，想把已经见过的人多认识一点', 'o')]),
        ('捡到一段地堡附近的留言，地图还标着别的录音。你会在现场听第一段，还是收齐回去再听？', 'QUEST HUD NOV',
         [('现场听，想把刚路过的画面和语气连起来', 's'), ('收齐一起听，怕隔开听漏了前后关系', 'c')]),
        ('到太阳能区域后遇到 Logan，日志里也有别的开放任务。你先听 Logan 的介绍，还是先看地图认路？', 'QUEST NOV HUD',
         [('先听介绍，想知道新地盘里谁在做什么', 'o'), ('先认路，这片地方头回来想先弄清方向', 'p')]),
    ]),
    ('这个冰封世界让你记住哪一幕', '每个替代对应不同画面和人物体验。', [
        ('在冰封城市走过一阵，最让你想起游戏的是街上安静下来，还是远处屋子看上去还能进去逛？', 'PC LAUNCH HUD',
         [('安静下来，雪盖住以前有人住的街很有感觉', 'a'), ('还能逛的屋子，走着就想知道拐过去有什么', 'w')]),
        ('到过太阳能区域后，你更记得成排板子形成的地图，还是和 Logan 说上话时他带来的新故事？', 'QUEST NOV PC',
         [('地图，一排排场景让我后来一下能认出来', 'a'), ('Logan 的故事，到了这里才明白这一段接谁', 's')]),
        ('第一次跑上 Finn 的塔，最记得的是从那里看到新的一段世界，还是总算又能联系 Icarus？', 'QUEST TRAVEL RADIO',
         [('看到的世界，高处看过才认出原来走的方向', 'w'), ('Icarus 的声音，联系等了那么久终于又有回应', 's')]),
    ]),
    ('跟着谁时觉得有故事', '狗、工程师和居民三种原生单人体验。', [
        ('后来回想骨洞那段，你记得最清楚的是那只狗从此跟在身边，还是自己找到洞后的那一小段路？', 'DOG DEV P27',
         [('狗跟上来，走出了洞就不像一开始那么孤单', 'o'), ('找到洞后的路，原来地图上的标记走起来这样', 'w')]),
        ('Rook 到了一个能修缮的定居点，你更记得他像回到了工程师老本行，还是那地方恢复后看上去有变化？', 'PC QUEST LAUNCH',
         [('像工程师，玩到这里感觉很像这个角色会做的事', 'r'), ('地方的变化，想接着看看修回去以后长什么样', 'a')]),
        ('在 Horizon 认识 Robyn 后，你更记得她在屋里交代的事，还是后来回这里总像回到一个熟地点？', 'DOG QUEST TRAVEL',
         [('她说的事，让这个小镇的前后有了联系', 's'), ('回到熟地点，走完一段回来总知道先去哪里', 'h')]),
    ]),
    ('基地使你留下来的是哪一点', '区别自建点、工作站成长与留档。', [
        ('放好自己的快速旅行点后，你记得最深的是家园更像出发点，还是很多旧路可以重新接起来？', 'NOV RADIO TRAVEL',
         [('像出发点，有地方可落脚才想放心走远些', 'h'), ('旧路能接起来，想了一会儿就能规划一整圈', 'y')]),
        ('蓝图列表长起来后，你更愿意回看做成的第一套工作台，还是最新打开、还没试用那一页？', 'HUD NOV VIDEO',
         [('第一套，那时终于能在自己屋里完成好几件事', 'g'), ('最新一页，想看看下次还能摆什么', 'i')]),
        ('在自己的图库翻到刚建基地那会儿的图。你更在意屋子的第一眼，还是对照现在到底添了多少？', 'HUD P27 PC',
         [('第一眼，当时那块地方还很空也想存下来', 'a'), ('添了多少，照着最初的样子能看到自己做的变化', 'g')]),
    ]),
    ('收下的故事或衣服怎么记', '用录音、服装和日志里的发现回顾动机。', [
        ('把地堡外的几段留言听完后，你更记得那些人的声音，还是终于把几段没连上的东西凑在一起？', 'QUEST HUD NOV',
         [('人的声音，那一段让我想知道他们后来怎样了', 's'), ('几段凑在一起，听齐了才看出先前漏了哪句', 'p')]),
        ('试穿过几套角色风格服装后，你更喜欢收齐不同人的款式，还是选一件一直让 Rook 穿着？', 'NOV PC QUEST',
         [('多收几套，换起来也能记住路上遇到的人', 'c'), ('固定一套，想认得出这是自己玩出来的 Rook', 'r')]),
        ('单人打到 House Camp 后回看任务日志，最想记住的是一路见过的居民，还是自己怎么接上失联的朋友？', 'QUEST LAUNCH RADIO',
         [('见过的居民，回来聊几次才觉得这地方熟了', 'o'), ('朋友的线索，从一点无线电声音一路跟到这儿', 's')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '以 Steam Windows《永冻纪元》虚构单人故事和游戏界面经历作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.permafrost', '永冻纪元 - Permafrost', ['steam-2254990'],
    'SpaceRocket Games／Toplitz Steam Windows 公开抢先体验（2026-11-27，public 26977304）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('仅用公开本体已开放的叙事任务、照片、游戏基地、狗伙伴、快速旅行与第一内容更新服装。',
           '人物及各地地名止于已公开原生 PC 单人可玩部分。',
           '另售指南、食谱、配乐和小说均不作答题经历。'),
)]
