"""SpaceEngine 0.991 public desktop branch, Planetarium mode."""
from question_authoring import pack, question, source


NAV = 'SE250_NAV'
MANUAL = 'SE250_MANUAL'
MAP = 'SE250_MAP'
SHOT = 'SE250_SHOT'
PUBLIC = 'SE250_PUBLIC'
SOURCES = [
    source(NAV, 'SpaceEngine 官方探索工具介绍', 'https://spaceengine.org/universe/easy-to-explore',
           'developer_manual', '自由相机、移动速度和飞往选中目标|星体浏览器、搜索、时间和轨道线'),
    source(MANUAL, 'SpaceEngine 官方操作手册：观测与镜头', 'https://spaceengine.org/manual/user-manual-0980/',
           'developer_manual', '天体名称搜索、居中和行星系浏览器|自由相机、视场、时间流向、曝光和界面截图',
           '旧版手册与官方现行功能介绍交叉使用，只取仍沿用的操作，不使用早期参数、快捷键或硬件门槛。'),
    source(MAP, 'SpaceEngine 开发者：宇宙地图', 'https://spaceengine.org/news/blog120220/',
           'developer_mechanics', '地图可以切换天体、转动和缩放|卫星轨道、星系结构、相邻天体和视角切换',
           '只用于说明现行产品仍有的地图交互，不使用早期地图层级按钮名称、截图里生成天体的标识或精确数量。'),
    source(SHOT, 'SpaceEngine 开发者：高分辨率截图工具', 'https://spaceengine.org/news/blog240611/',
           'developer_mechanics', '设定分辨率、照片格式、地表细节与分块|亮星的泛光与黑洞附近截图的画质限制',
           '文章描写工具首次测试，正式可用另见 Steam 公告；题目不依赖 Pro 功能或确切默认值。'),
    source(PUBLIC, 'Steam 上的 SpaceEngine 官方公告：正式发布 0.991 及地点列表',
           'https://store.steampowered.com/oldnews/?appgroupname=SpaceEngine&appids=314650&feed=steam_community_announcements',
           'official_release_notes', '0.991 已进入公开分支|宇宙生成会重置旧地址|可保存观测地点和使用精选地点|高分辨率截图已进入正式分支',
           '只问同一版本内的观测与收藏，不承诺旧版本的生成星体可按同一个名字或地点访问。'),
]
for record in SOURCES:
    record['checked_at'] = '2026-12-01'


def slot(number, scene, purpose, first, second, third):
    first_text, first_choices, first_signals, first_source = first
    second_text, second_choices, second_signals, second_source = second
    third_text, third_choices, third_signals, third_source = third
    alt = (second_text, second_choices, second_signals)
    result = question(number, scene, first_text, first_choices, first_signals, purpose, first_source, alt)
    result['variants'][1]['source_ids'] = second_source.split()
    third_row = question(number, scene, third_text, third_choices, third_signals, purpose, third_source, alt)
    last = third_row['variants'][0]
    last.update(key='ALT2', scene=scene + '的第三个场景')
    result['variants'].append(last)
    return result


QUESTIONS = [
    slot(1, '刚到一处怎么逛', '比较自己挑目标、看清星系结构和逛近处。',
        ('刚飞到木星旁。木星占了大半个画面，行星系浏览器还能展开它的卫星。你先往哪儿看？',
         '贴近木星云带，沿着纹路飞一段|打开浏览器，挑一颗木星的卫星飞过去|把镜头拉远，看看木星和卫星怎么排', 'w self_selected_goal_progress navigation_information_review', NAV+' '+MANUAL),
        ('选中了仙女座星系。还没靠近，宇宙地图上已经能点到它。你想怎么到那里？',
         '按自动飞行，直接靠近看看|先在地图里转一圈，分清它和银河系的位置|自己调速度，顺着画面里的方向飞过去', 'stated_objective_progress navigation_information_review w', NAV+' '+MAP),
        ('刚到土星。你想看得更近一点，旁边既有行星环，也有可以选中的卫星。先去哪儿？',
         '低速掠过土星环边缘|从卫星列表找一颗没去过的，飞过去|先移到能同时看到行星和环的角度', 'w self_selected_goal_progress style_director', NAV+' '+MANUAL)),
    slot(2, '时间该怎么拨', '比较抓一个瞬间、看变化和重放现象。',
        ('镜头对着木星。加快时间后，卫星开始明显挪动。你要看它们怎么走，会怎样调？',
         '保持快放，看几颗卫星走一阵|开轨道线，对着线看谁在前后|有一颗快掠过木星时停住，细看那一帧', 'simulation_process_observation navigation_information_review scene_inspection', NAV+' '+MANUAL),
        ('站在一颗行星的地表，恒星快从地平线上升起来了。你想怎么等这一幕？',
         '先快放到它露出来，再调回慢一点|把时间定住，挪镜头观察地平线|先让它升过去，再倒着放回升起前', 'simulation_process_observation style_director try_action_variant', NAV+' '+MANUAL),
        ('你调快了时间，月亮刚从原本好看的位置滑出画面。下一步呢？',
         '倒放，等它回到构图里再停|把时间调回现实时间，看看今天的月亮|保留快放，把镜头重新对准月亮看后续', 'style_director environment_setting_options_review simulation_process_observation', NAV+' '+MANUAL)),
    slot(3, '轨道和画面怎么取舍', '看玩家如何用地图尺度、轨道或自然视景。',
        ('土星卫星的轨道线挤在一起。你只想看清泰坦的位置，会先怎么做？',
         '进地图缩到土星附近，把视角转开|在行星系浏览器选泰坦，把它居中|关轨道线，按住镜头看它和土星的相对位置', 'navigation_information_review stated_objective_progress simulation_process_observation', NAV+' '+MAP+' '+MANUAL),
        ('你在太阳系地图里同时看见了地球和火星的轨道。想看得更明白时，你会从哪儿入手？',
         '把地图转到俯视，看两圈怎么套|把地图压到侧面，看轨道差多少|先关地图，飞到火星旁认一认这颗星', 'navigation_information_review simulation_process_observation w', MAP+' '+NAV),
        ('银河系地图拉远后，全是标签和连线。你会保留什么？',
         '留着标签，挑个没去过的对象|留下地图网格，转一转看星系盘的厚度|把线和字都关了，看完整的旋臂', 'w navigation_information_review style_director', MAP)),
    slot(4, '着陆后往哪飞', '区别地表闲逛、选景和先摸索镜头操作。',
        ('落在火星地表后，前面是起伏的山脊，后面还是平原。你下一段怎么飞？',
         '放慢速度，低飞沿着山脊走|往上升一些，把山脊和平原一起看|在空旷处先练几次升降和转向', 'w style_director t', NAV+' '+MANUAL),
        ('刚落到一颗程序生成的冰卫星，前方有一片阴影。你会把镜头往哪儿带？',
         '低飞进去，看看阴影里有什么|抬起来找出挡光的是哪段地形|先保持高度，绕到能看见明暗分界的位置', 'w scene_inspection style_director', NAV+' '+MANUAL),
        ('从月面上看到地球靠近地平线。你还在缓慢移动。你会怎么调整？',
         '停一会儿，等地球更贴地平线再截|换到高处，让地球和脚下地形同框|先把地球居中，拉近看看它的轮廓', 'style_director w scene_inspection', MANUAL+' '+NAV)),
    slot(5, '光和构图先调哪里', '比较改变镜头操作、曝光和构图时的优先顺序。',
        ('太阳一进画面，视野里原本可见的暗星就难找了。你想看清它，会先动哪儿？',
         '转相机，让太阳先出画|切换自动曝光，对比暗星能亮到什么程度|把画面缩到暗星附近，看看还能不能和太阳同框', 'scene_inspection creative_edit_trial style_director', NAV+' '+MANUAL),
        ('土星环刚好横过画面。你想做张截图，会先怎么调？',
         '缩小视场，让环纹在图里更明显|旋转镜头，把环摆成斜线|换个位置，把土星和环一起放进画面', 'scene_inspection style_director creative_edit_trial', NAV+' '+MANUAL),
        ('一颗亮星周围的泛光盖住了旁边的背景。你还想拍这片区域，会怎么试？',
         '调低泛光，重新看背景|把亮星挪到画面外再拍|让泛光留在边上，重排这张图的构图', 'creative_edit_trial scene_inspection style_director', SHOT+' '+MANUAL)),
    slot(6, '从浏览器挑下一站', '区分有目标的查找、顺手出发和观察比较。',
        ('在行星系浏览器里展开了木星的卫星。你没想好下一站。你怎么选？',
         '点进一颗之前没去过的卫星|先沿着列表挑和刚看过的差别最大的|先回到木星，把卫星放在同一个参照里看', 'w scene_inspection navigation_information_review', NAV+' '+MANUAL),
        ('星体搜索框里已经输入了目标的前几个字，出现几个匹配。你打算下一步做什么？',
         '补全自己原来要找的天体名|点列表里一个没见过的匹配项|先选中目标让镜头居中，暂时不飞过去', 'stated_objective_progress w scene_inspection', NAV+' '+MANUAL),
        ('地图刚拉出太阳系范围，附近已经能选到其他恒星。下一站你怎么定？',
         '在地图里挑邻近的一颗直接飞过去|先按名字找一颗我想看的星|先把视角拉开，看太阳周围的星怎么分布', 'w self_selected_goal_progress navigation_information_review', MAP+' '+NAV)),
    slot(7, '照片是给自己看还是讲清楚', '比较图像表达、保留观测信息和相机试验。',
        ('刚找到能拍下火星地表的角度，画面也带着天体名和时间。你要保存哪种截图？',
         '拍纯画面，留下地形和天色|保留界面，回头还能看时间和位置|先停住，换两种角度拍了再比较', 'style_director game_recording creative_edit_trial', MANUAL+' '+PUBLIC),
        ('你准备拿大尺寸截图留下一张月面照片。高分辨率工具里可以调地表细节和成图大小。你先试什么？',
         '先加地表细节，看近处能不能多留下几层纹理|先试一张现在的构图，确认没有切掉想留的地平线|按准备展示的尺寸定下来，直接截图', 'creative_edit_trial style_director stated_objective_progress', SHOT+' '+PUBLIC),
        ('你暂停在一个星系外，想给朋友讲你为什么停在这里。你会留什么？',
         '留一张没有界面的正面照，给他看旋臂|留一张带天体名的截图，方便他自己搜|多留一个侧面角度，看得出星系盘是厚是薄', 'style_director game_recording simulation_process_recording', NAV+' '+MANUAL+' '+MAP)),
    slot(8, '要离开了留不留这站', '比较留下可回访位置、留下图片和接着找新地点。',
        ('你找到一颗喜欢的程序生成行星。就要切去下一站。你想留个什么？',
         '把这个观察位置存进地点列表|截一张没有界面的地表照|记它的名字，顺便看看它那颗恒星还有谁', 'self_selected_goal_progress style_director w', PUBLIC+' '+MANUAL),
        ('你回到以前存过的一处地点，镜头刚好停在原来看星环的角度。你想接着做什么？',
         '留在这个视角，调时间等合适的光线|从这儿出发，绕到星环另一侧|打开地点列表，去下一个以前存过的位置', 'style_director w self_selected_goal_progress', PUBLIC+' '+NAV),
        ('你选中一个精选地点，但地图上也有一颗你没去过的临近星。今天先去哪儿？',
         '进精选地点，看看它预设的观测角度|去那颗临近星，自己找个好看的角度|留在地图，先弄清这两处相隔多远', 'scene_inspection w navigation_information_review', PUBLIC+' '+MAP)),
    slot(9, '最记得哪次放大或拉远', '让玩家回忆真实的视角变化和对应偏好。',
        ('回想第一次飞到土星附近，哪一幕你记得最清楚？',
         '远远看着土星从亮点变成有环的圆盘|贴近环边，看到画面里一层一层的纹理|拉远后在轨道线上认出几颗卫星各在哪', 'feedback_engine scene_inspection navigation_information_review', NAV+' '+MANUAL),
        ('你从太阳系地图一路拉远过。哪个变化最吸引你？',
         '月球轨道和地球一同进入画面|原来互相分散的恒星出现在同一片空间|拉到能看见一整片星系旋臂的那一刻', 'simulation_process_observation navigation_information_review style_director', MAP),
        ('你第一次降到地表时，最想多看哪段？',
         '从全景变成能贴着坡面飞的过程|停下后，从这个地方看一眼天上的母星|自己转动镜头，找出最合适的地平线位置', 'feedback_engine scene_inspection style_director', NAV+' '+MANUAL)),
    slot(10, '重开会试什么', '回顾重访时想练惯用操作、试对照还是深入看细节。',
        ('如果重走一次飞到月球的过程，你会特意试哪个环节？',
         '练从较快飞行切成近地慢飞|一回用自动前往，一回自己靠近，看看差别|从同一地点换个视场，找更好看的地球位置', 't try_action_variant style_director', NAV+' '+MANUAL),
        ('如果再去木星边录一段观察，你会怎样处理时间？',
         '先定一个能看出卫星移动的速度|在想看的位置暂停，再从那个时刻重新看|正放倒放各看一遍，记下遮挡是怎么变化的', 'simulation_process_observation scene_inspection simulation_process_recording', NAV+' '+MANUAL),
        ('如果再拍一次星云，你更想重试哪一步？',
         '换窄一点的视场，只拍它的一小块|保留宽视场，把周围的亮星一起构进画面|先截一张，再对比开关自动曝光时背景的变化', 'scene_inspection style_director creative_edit_trial', NAV+' '+MANUAL)),
    slot(11, '为什么继续逛了一站', '回顾玩家继续观察的实际理由，避免把时间长短当能力。',
        ('你从火星继续飞出去时，最可能是什么把你留在了太阳系？',
         '我还想找同一片地形太阳落下时的样子|我看到浏览器里还有个没去过的目标|我想从地图里弄清火星和邻近行星的轨道', 'style_director w navigation_information_review', NAV+' '+MAP+' '+MANUAL),
        ('在一颗程序生成的行星上，有什么会让你先不换地方？',
         '我的镜头落在一条没飞过的山脊旁|星光刚从地平线那一侧露出来|我已经找到值得存下的视角，想再换个时间拍', 'w simulation_process_observation style_director', NAV+' '+PUBLIC),
        ('逛完一颗卫星，你什么情况下会去看它绕着转的行星？',
         '我想把卫星和行星摆在同一张画里|我想在地图里核对它们之间的轨道|我想继续选一个新地点，看看行星本身是什么样', 'style_director navigation_information_review w', NAV+' '+MAP+' '+MANUAL)),
    slot(12, '离开前最想保留的东西', '回顾玩家愿意保留的是地点、记录、图片还是探索方向。',
        ('这次你从银河系地图挑了好几站。关游戏前，你最想留下一样什么？',
         '给有意思的那站留一个可回去的地点|留一张带名字的截图，记清今天看过谁|留一张不带界面的图，就记住那个画面', 'self_selected_goal_progress game_recording style_director', MAP+' '+PUBLIC+' '+MANUAL),
        ('你在一颗行星上看完了整次日出。如果回头只看一个东西，你会留下什么？',
         '留下那处观察地点，下次自己再等一回|带时间截一张，知道自己调到哪一刻|只截恒星刚越过地平线的那一帧', 'self_selected_goal_progress game_recording style_director', NAV+' '+PUBLIC+' '+MANUAL),
        ('今天绕着土星环看了好几圈。你最愿意把哪样东西留给下次？',
         '保存眼前这个斜看星环的地点|记下已去过的卫星，留几颗下回找|记住逆光和顺光两种角度，回来看差别', 'self_selected_goal_progress game_recording simulation_process_recording', NAV+' '+PUBLIC+' '+MANUAL)),
]

PACKS = [pack('spaceeng250', '太空引擎', ['steam-314650'],
              'PC 0.991 天文馆模式', QUESTIONS,
              ['沿用公开版的天文馆功能，覆盖飞行相机、天体地图、时间和截图。',
               '程序生成天体一律使用描述，不依赖旧坐标、随机种子或固定星体名。'])]
