LANG = 'vn'
CC = 'VN'
TAGS = ['#thongcaobaochi', '#PR', '#doanhnghiepnhovavua', '#truyenthong', '#marketing']
def times(pillar):
    return {'linkedin': '08:30 (GMT+7)', 'instagram_facebook': '11:30 (GMT+7)' if pillar in ('EDU', 'PROMO') else '20:00 (GMT+7)'}

SRC_PRICE = 'vritimes.com/vn/service/pricing'
HN = 'Harcup & O\'Neill, Journalism Studies (2017)'
CI26 = 'Cision, State of the Media 2026'

POSTS = [
# 1 ── W1Tue EDU carousel: giá trị tin tức
dict(slot='W1Tue', pillar='EDU', format='carousel', slug='gia-tri-tin-tuc-vi-sao-bien-tap-vien-chon',
 title='Vì sao biên tập viên chọn câu chuyện này: 15 giá trị tin tức đã được kiểm chứng', cta='Lưu lại để kiểm tra câu chuyện tiếp theo', src=['HN'], tags=['#giatritintuc', '#PRtips'],
 slides=[
  dict(t='cover', tag='thông cáo báo chí 101', title='vì sao biên tập viên chọn *câu chuyện khác*, không phải của bạn', sub='15 giá trị tin tức, đã kiểm chứng'),
  dict(t='point', n='711', title='bài báo, *đọc từng bài*', body='Hai nhà nghiên cứu báo chí Tony Harcup và Deirdre O\'Neill phân tích 711 bài trên các tờ báo quốc gia của Anh. Kết luận: một câu chuyện thường phải đáp ứng **ít nhất một, tốt hơn là nhiều**, trong 15 giá trị tin tức.', src=HN),
  dict(t='stat', big='#2', label='*bất ngờ* đứng thứ hai', body='Tin xấu đứng đầu (442 bài), bất ngờ thứ hai (345). Tin tốt, loại doanh nghiệp hay công bố nhất, chỉ đứng thứ 9 (137).', src=HN),
  dict(t='list', title='6 giá trị doanh nghiệp *dùng được ngay*', items=['**Độc quyền**: dữ liệu hoặc quyền tiếp cận người khác không có', '**Bất ngờ**: sự tương phản hoặc điều khác thường', '**Quy mô**: bao nhiêu người chịu tác động', '**Liên quan**: vì sao độc giả này cần quan tâm', '**Hình ảnh, âm thanh**: ảnh hoặc biểu đồ đáng đăng', '**Tiếp nối**: gắn với vấn đề đang được đưa tin']),
  dict(t='compare', title='cùng tin, *cơ hội khác*', left=dict(h='một giá trị (tin tốt)', items=['"Chuỗi cà phê Đà Nẵng khai trương chi nhánh mới"']), right=dict(h='ba giá trị', items=['"Chi nhánh thứ 6 của chuỗi cà phê Đà Nẵng tuyển 40 thanh niên địa phương, giảm 30% rác thải thực phẩm khi chạy thử"'])),
  dict(t='point', title='tin tốt cần *động cơ thứ hai*', body='"Chúng tôi ra mắt" là tin tốt, mà tin tốt đơn thuần nằm gần cuối danh sách. Hãy ghép với một con số (quy mô), góc nhìn địa phương (liên quan) hoặc phát hiện không ai ngờ (bất ngờ).'),
  dict(t='cta', title='trước khi gửi: câu chuyện có *2 giá trị* nào?', items=['Khoanh chúng trong bản nháp', 'Nếu chỉ có một, thêm dữ liệu hoặc góc địa phương', 'Mở bài bằng giá trị mạnh nhất'], sources=[HN]),
 ],
 cap=dict(
  hook='Vì sao biên tập viên chọn câu chuyện khác mà không phải của bạn? Nghiên cứu đã kiểm chứng trên 711 bài báo. 📰',
  lines=['Harcup & O\'Neill (Journalism Studies): một câu chuyện thường cần ít nhất một, tốt hơn là nhiều, trong 15 giá trị tin tức.', '', 'Điều bất ngờ: tin tốt chỉ đứng thứ 9. Tin xấu đứng đầu, bất ngờ thứ hai.', '', '6 giá trị doanh nghiệp dùng được:', '• Độc quyền (dữ liệu riêng)', '• Bất ngờ (tương phản, khác thường)', '• Quy mô (bao nhiêu người)', '• Liên quan (vì sao độc giả quan tâm)', '• Hình ảnh (ảnh đáng đăng)', '• Tiếp nối (gắn với vấn đề đang nóng)'],
  li_hook='Phần lớn thông báo của doanh nghiệp là "tin tốt". Trong nghiên cứu 711 bài báo, tin tốt xếp thứ 9 trên 10.\nĐiều đó giải thích vì sao nhiều email pitch không được phản hồi.',
  li_body=['Tony Harcup và Deirdre O\'Neill (Journalism Studies, 2017) phân tích 711 bài trên các tờ báo quốc gia của Anh và kết luận rằng một câu chuyện thường phải đáp ứng ít nhất một, tốt hơn là nhiều, trong 15 giá trị tin tức. Khi đối chiếu với danh sách cũ của họ, tin xấu xuất hiện nhiều nhất (442 bài), bất ngờ thứ hai (345), tin tốt thứ chín (137).', 'Với doanh nghiệp Việt, điều này không có nghĩa là tạo drama. Nó có nghĩa là cho tin tốt một "động cơ thứ hai":'],
  li_points=['Độc quyền: dữ liệu gốc hoặc dành quyền đăng trước cho một cơ quan báo chí.', 'Bất ngờ: sự tương phản hoặc kết quả không ai ngờ.', 'Quy mô: số người, cửa hàng hoặc khách hàng chịu tác động.', 'Liên quan: lý do rõ ràng vì sao độc giả của tờ báo đó cần quan tâm.', 'Hình ảnh và tiếp nối: ảnh đáng đăng, hoặc liên hệ với vấn đề đang được đưa tin.'],
  li_close='Hãy lấy thông báo tiếp theo của bạn và khoanh các giá trị tin tức nó đáp ứng. Nếu chỉ có một, bản nháp chưa sẵn sàng.',
  fb='Vì sao biên tập viên chọn câu chuyện này mà bỏ qua câu chuyện khác? Các nhà nghiên cứu đã kiểm chứng 15 "giá trị tin tức" trên 711 bài báo. Đây là cách áp dụng cho thông báo tiếp theo của bạn 👇')),

# 2 ── W1Thu FUN single: 97% DNNVV
dict(slot='W1Thu', pillar='FUN', format='single', slug='doanh-nghiep-nho-va-vua-chiem-97-phan-tram',
 title='Doanh nghiệp nhỏ và vừa chiếm khoảng 97% tổng số doanh nghiệp', cta='Tag một chủ doanh nghiệp có câu chuyện đáng lên báo', src=['VN2'], tags=['#doanhnghiep', '#FunFact'],
 slides=[dict(t='single_stat', tag='fun fact', pre='doanh nghiệp nhỏ và vừa chiếm khoảng', big='97%', label='tổng số *doanh nghiệp* Việt Nam', body='Phần lớn câu chuyện kinh doanh nằm ở đây. Nhưng chỉ một phần nhỏ từng được viết thành tin mà toà soạn dùng được.', sub='có tin? viết thông cáo', src='VCCI / Bộ KH&ĐT')],
 cap=dict(
  hook='Doanh nghiệp nhỏ và vừa chiếm khoảng 97% tổng số doanh nghiệp Việt Nam. Bao nhiêu trong số đó từng lên báo? 🤔',
  lines=['Theo Bộ KH&ĐT (VCCI dẫn lại):', '• DNNVV chiếm khoảng 97% tổng số doanh nghiệp', '', 'Mở chi nhánh, đơn hàng xuất khẩu đầu tiên, tuyển thêm 30 người ở một tỉnh: đó đều là chất liệu cho báo địa phương và báo kinh tế.', 'Phần lớn chưa từng được viết thành thông cáo mà toà soạn dùng ngay được.'],
  li_hook='Doanh nghiệp nhỏ và vừa chiếm khoảng 97% tổng số doanh nghiệp Việt Nam (Bộ KH&ĐT, qua VCCI).\nTỷ lệ của họ trên trang tin kinh tế nhỏ hơn nhiều.',
  li_body=['Con số này thường được đọc như một chỉ số kinh tế. Chúng tôi đọc nó như một khoảng trống truyền thông: phần lớn doanh nghiệp có câu chuyện, nhưng hiếm khi kể theo định dạng mà nhà báo dùng được.', 'Những câu chuyện báo địa phương và báo kinh tế thường đăng khi được chuẩn bị tốt:'],
  li_points=['Tuyển dụng: việc làm mới tại một địa phương, có số lượng và góc nhìn con người.', 'Mở rộng: chi nhánh hoặc nhà xưởng mới, kèm vốn đầu tư và công suất.', 'Xuất khẩu: lô hàng đầu tiên sang thị trường mới, kèm sản lượng và điểm đến.', 'Tác động: nông dân, nhà cung cấp hoặc cộng đồng được hưởng lợi, có số liệu.'],
  li_close='Nếu bạn điều hành một doanh nghiệp nhỏ và vừa, điều nào trong bốn điều trên đã xảy ra ở doanh nghiệp bạn năm qua?',
  fb='Fun fact: doanh nghiệp nhỏ và vừa chiếm khoảng 97% tổng số doanh nghiệp Việt Nam. Nếu doanh nghiệp bạn là một trong số đó, câu chuyện của bạn cũng đáng được đưa tin 💙')),

# 3 ── W1Sat VIRAL single: 86%
dict(slot='W1Sat', pillar='VIRAL', format='single', slug='unpopular-opinion-gui-500-email-khong-phai-chien-luoc',
 title='Unpopular opinion: gửi thông cáo tràn lan tới 500 email không phải là chiến lược', cta='Gửi cho người quản lý danh sách báo chí', src=['CI26'], tags=['#PRlife', '#quanhebaochi'],
 slides=[dict(t='single_stat', tag='unpopular opinion', pre='gửi thông cáo tới 500 email *không phải chiến lược*.', tsize=60, big='86%',
   label='nhà báo từ chối pitch *không liên quan*', body='Gửi cho 20 người viết đúng mảng của bạn, không phải 500 người không viết.', sub='mục tiêu 2027: gửi ít hơn, trúng hơn', src=CI26)],
 cap=dict(
  hook='Unpopular opinion: gửi thông cáo báo chí tràn lan tới 500 email không phải là chiến lược. 🙃',
  lines=['86% nhà báo cho biết họ sẽ từ chối pitch không liên quan tới độc giả hoặc mảng họ phụ trách (Cision, State of the Media 2026).', '79% dễ phản hồi hơn nếu pitch liên quan tới họ.', '', 'Danh sách ngắn mà đúng tốt hơn danh sách dài mà trượt.', '', 'Đồng ý hay không? 👇'],
  ig_cta='Gửi cho người quản lý danh sách báo chí của team. Link ở bio.',
  li_hook='86% nhà báo nói sẽ từ chối pitch không liên quan tới độc giả hoặc mảng họ phụ trách.\nVậy vì sao danh sách báo chí của nhiều team vẫn ngày càng dài?',
  li_body=['Con số này đến từ Cision State of the Media 2026 (hơn 1.800 nhà báo trên toàn cầu). Mặt tích cực: 79% dễ tương tác hơn với pitch liên quan tới họ.', 'Danh sách dài trông như làm việc chăm chỉ. Thực tế, nó khiến nhà báo quen bỏ qua tên bạn. Một thói quen tốt hơn cho 2027:'],
  li_points=['Bắt đầu từ câu chuyện, rồi tìm 20 nhà báo viết đúng mảng đó.', 'Đọc ba bài gần nhất của họ trước khi viết pitch.', 'Nói ngay câu đầu vì sao câu chuyện phù hợp với độc giả của họ.', 'Dùng phân phối rộng cho độ phủ và lưu trữ, và pitch cá nhân cho những nhà báo quan trọng nhất.'],
  li_close='Team bạn đang ở phía nào: danh sách dài hay danh sách ngắn?',
  fb='Hot take cho team PR và marketing: danh sách báo chí dài hơn không có nghĩa là tốt hơn. 86% nhà báo từ chối pitch không liên quan 👇')),

# 4 ── W2Tue EDU carousel: PESO
dict(slot='W2Tue', pillar='EDU', format='carousel', slug='mo-hinh-peso-thong-cao-bao-chi-nam-o-dau',
 title='Mô hình PESO: thông cáo báo chí nằm ở đâu', cta='Lưu lại cho kế hoạch chiến dịch tiếp theo', src=['PESO'], tags=['#PESO', '#chienluocmarketing'],
 slides=[
  dict(t='cover', tag='chiến lược pr', title='thông cáo báo chí nằm ở đâu trong *mô hình PESO*?', sub='paid · earned · shared · owned'),
  dict(t='list', title='*4 loại* truyền thông', intro='Mô hình PESO của Gini Dietrich (ra mắt năm 2014):', items=['**Paid**: quảng cáo, nội dung tài trợ, email marketing', '**Earned**: quan hệ báo chí, truyền thông được đưa tin', '**Shared**: mạng xã hội', '**Owned**: những gì nằm trên website hoặc blog của bạn'], src='Spin Sucks, PESO Model'),
  dict(t='point', n='3/4', title='một thông cáo chạm tới *ba* loại truyền thông', body='**Earned** khi được báo đăng. **Owned** khi nằm trên trang newsroom của bạn. **Shared** khi đội ngũ và đối tác chia sẻ. Paid là tuỳ chọn: chỉ đẩy những gì đã hiệu quả.'),
  dict(t='compare', title='gửi một lần vs *tích hợp*', left=dict(h='gửi một lần', items=['Thông cáo được gửi đi', 'Không ai chia sẻ', 'Không có trang trên website', 'Kết quả: "có vài đường link"']), right=dict(h='tích hợp', items=['Thông cáo + trang newsroom', 'Founder đăng trên LinkedIn', 'Pitch tới 3 nhà báo phù hợp', 'Chạy quảng cáo bài hiệu quả nhất'])),
  dict(t='list', title='kế hoạch PESO *4 tuần* cho một thông báo', items=['Tuần 1 **owned**: trang newsroom, FAQ, hình ảnh', 'Tuần 2 **earned**: thông cáo + pitch riêng', 'Tuần 3 **shared**: đội ngũ & đối tác chia sẻ bài báo', 'Tuần 4 **paid**: ngân sách nhỏ cho bài tốt nhất']),
  dict(t='point', title='ví dụ', body='Một thương hiệu gốm Bát Tràng công bố đơn hàng xuất khẩu sang Nhật: **owned** trang newsroom với ảnh quy trình, **earned** thông cáo + pitch tới mảng kinh tế và đời sống, **shared** chủ xưởng và nghệ nhân chia sẻ bài báo, **paid** đẩy bài hiệu quả nhất trên Facebook.'),
  dict(t='cta', title='lên kế hoạch thông cáo *cùng* ba loại còn lại', items=['Gắn mỗi tài sản với P, E, S hoặc O', 'Mỗi thông báo cần một trang owned', 'Chỉ đẩy những gì earned media đã chứng minh'], sources=['Spin Sucks, PESO Model']),
 ],
 cap=dict(
  hook='Thông cáo báo chí nằm ở đâu trong mô hình PESO? Câu trả lời: ở ba trong bốn. 🧩',
  lines=['PESO = Paid, Earned, Shared, Owned (Gini Dietrich, 2014).', '', 'Một thông cáo có thể là:', '• Earned (được báo đăng)', '• Owned (trang newsroom của bạn)', '• Shared (đội ngũ & đối tác chia sẻ)', '', 'Paid đi sau cùng: đẩy những gì đã hiệu quả.', '', 'Lướt để xem kế hoạch 4 tuần cho một thông báo.'],
  li_hook='Thông cáo báo chí không chỉ là "việc của PR". Trong mô hình PESO, một thông cáo chạm tới ba trong bốn loại truyền thông.\nPhần lớn team chỉ dùng một.',
  li_body=['Mô hình PESO của Gini Dietrich (ra mắt năm 2014 cùng cuốn sách Spin Sucks) chia truyền thông thành paid, earned, shared và owned. Một thông báo có thể phát huy ở gần như tất cả, nếu được lên kế hoạch từ đầu.', 'Cấu trúc 4 tuần đơn giản:'],
  li_points=['Tuần 1, owned: trang newsroom có thông cáo, FAQ và hình ảnh tải về được.', 'Tuần 2, earned: phân phối thông cáo và gửi pitch riêng tới danh sách nhà báo phù hợp.', 'Tuần 3, shared: founder và đội ngũ chia sẻ bài báo; đối tác chia sẻ lại.', 'Tuần 4, paid: dành ngân sách nhỏ cho nội dung có hiệu quả tự nhiên tốt nhất.'],
  li_close='Team bạn hay bỏ qua chữ cái nào nhất?',
  fb='Paid, Earned, Shared, Owned: một thông cáo báo chí có thể phát huy ở ba trong số đó. Đây là kế hoạch 4 tuần đơn giản 👇')),

# 5 ── W2Thu EDU carousel: kim tự tháp ngược
dict(slot='W2Thu', pillar='EDU', format='carousel', slug='kim-tu-thap-nguoc-viet-lai-sapo',
 title='Viết lại sapo theo kim tự tháp ngược', cta='Lưu lại cho bản nháp tiếp theo', src=['NNG'], tags=['#thongcaobaochi', '#kynangviet'],
 slides=[
  dict(t='cover', tag='phòng khám viết', title='viết lại sapo theo *kim tự tháp ngược*', sub='có ví dụ trước & sau'),
  dict(t='point', title='quan trọng nhất *lên đầu*', body='Kim tự tháp ngược đặt các dữ kiện chính (ai, cái gì, khi nào, ở đâu, vì sao) lên đầu, chi tiết ở sau. Nielsen Norman Group nhận thấy cách viết này giúp hiểu nhanh hơn và phù hợp với người đọc lướt.', src='Nielsen Norman Group (2018)'),
  dict(t='point', title='trước', exlab='trước', body='Nghe quen không?', ex='"Công ty TNHH ABC, đơn vị tiên phong hàng đầu trong lĩnh vực bao bì xanh, trân trọng thông báo rằng sau nhiều tháng nghiên cứu, công ty đã chính thức đưa vào vận hành cơ sở mới…"'),
  dict(t='point', title='sau', exlab='sau', body='Cùng dữ kiện, sắp xếp lại. Biên tập viên chỉ cần đọc câu đầu là có tin.', ex='"Một nhà sản xuất bao bì tại Bình Dương khánh thành nhà máy 30 tỷ đồng ngày 4/1, mỗi năm tái chế 3.000 tấn chai dầu ăn đã qua sử dụng thành hộp đựng thực phẩm."'),
  dict(t='list', title='*thứ tự* hiệu quả', items=['Sapo: 5W1H trong một đến hai câu', 'Con số chứng minh tầm quan trọng', 'Một trích dẫn có quan điểm', 'Bối cảnh và thông tin nền', 'Giới thiệu doanh nghiệp và liên hệ báo chí']),
  dict(t='point', title='phép thử *cắt từ dưới lên*', body='Xoá hai đoạn cuối. Tin còn đó không? Nếu ý chính thật sự nằm ở cuối bài, hãy đưa nó lên đầu.'),
  dict(t='cta', title='ba câu hỏi cho *mọi sapo*', items=['Người đọc dừng ở đây có biết tin chưa?', 'Có con số trong hai câu đầu không?', 'Câu mở đầu là tên công ty, hay là tin?'], sources=['Nielsen Norman Group (2018)']),
 ],
 cap=dict(
  hook='Sapo thông cáo báo chí của bạn, trước và sau khi áp dụng kim tự tháp ngược. Cùng dữ kiện, khác kết quả. ✍️',
  lines=['Kim tự tháp ngược = thông tin quan trọng nhất lên đầu, chi tiết theo sau.', 'Nielsen Norman Group: giúp hiểu nhanh hơn và phù hợp với người đọc lướt.', '', 'Thứ tự:', '1. Sapo (5W1H)', '2. Con số chứng minh tầm quan trọng', '3. Một trích dẫn có quan điểm', '4. Bối cảnh', '5. Giới thiệu doanh nghiệp + liên hệ', '', 'Thử phép "cắt từ dưới lên" với bản nháp tiếp theo.'],
  li_hook='Nhiều sapo thông cáo báo chí mở đầu bằng tên công ty và kết thúc bằng tin.\nNgười đọc, và biên tập viên, đọc theo chiều ngược lại.',
  li_body=['Kim tự tháp ngược đặt thông tin quan trọng nhất lên đầu. Nghiên cứu của Nielsen Norman Group (Amy Schade, 2018) cho thấy cách viết này giúp hiểu tốt hơn, giảm công sức đọc và khớp với cách mọi người đọc trên màn hình.', 'Ba điểm chúng tôi kiểm tra ở mọi sapo:'],
  li_points=['Người đọc dừng sau câu đầu tiên có còn nắm được tin không?', 'Có con số cụ thể trong hai câu đầu không?', 'Câu mở đầu nói điều gì đã thay đổi, thay vì "Công ty X trân trọng thông báo"?', 'Phép thử cắt từ dưới lên: xoá hai đoạn cuối. Nếu tin biến mất, nghĩa là nó đặt sai chỗ.'],
  li_close='Ví dụ trước/sau nằm trong file PDF phía trên. Biên tập viên của bạn sẽ chọn bản nào?',
  fb='Sửa một chút, khác biệt lớn: đưa tin lên đầu. Xem ví dụ trước & sau bên trong 👇')),

# 6 ── W2Sat FUN carousel: nhà báo 2026
dict(slot='W2Sat', pillar='FUN', format='carousel', slug='nha-bao-nam-2026-qua-6-con-so',
 title='Nhà báo năm 2026 qua 6 con số', cta='Chia sẻ cho team truyền thông', src=['CI26'], tags=['#baochi', '#FunFact'],
 slides=[
  dict(t='cover', tag='fun fact', title='nhà báo năm 2026, *qua 6 con số*', sub='khảo sát 1.800+ nhà báo', icons=['news', 'chart', 'mega'], art='frames'),
  dict(t='stat', big='50%', label='cho rằng *tin giả* là thách thức lớn nhất', body='Hãy làm thông cáo dễ kiểm chứng: người phát ngôn có tên, số liệu có nguồn, đầu mối liên hệ hoạt động.', src=CI26),
  dict(t='stat', big='49%', label='gặp khó vì *thiếu nguồn lực*', body='Toà soạn ít người hơn, việc nhiều hơn. Nội dung dùng được ngay sẽ thắng.', src=CI26),
  dict(t='stat', big='62%', label='dùng *LinkedIn* cho công việc, nhiều nhất', body='Trang công ty và hồ sơ của lãnh đạo giờ là một phần phòng báo chí của bạn.', src=CI26),
  dict(t='stat', big='53%', label='phản đối người làm PR *dùng AI*', body='Chỉ 21% ủng hộ. Họ lo ngại: spam, bài viết kém chất lượng, thiếu cá nhân hoá.', src=CI26),
  dict(t='stat', big='84%', label='sẵn lòng nhận *email giới thiệu*', body='Kể cả khi chưa có câu chuyện để pitch. Hãy làm quen trước khi bạn cần.', src=CI26),
  dict(t='cta', title='ý nghĩa với *thông cáo tiếp theo*', items=['Mọi dữ kiện đều kiểm chứng được', 'Viết để toà soạn bận rộn dùng được ngay', 'Dùng AI để nháp, không dùng cho dữ kiện hay trích dẫn'], sources=[CI26]),
 ],
 cap=dict(
  hook='Nhà báo năm 2026 qua 6 con số. Con số thứ 5 có thể thay đổi cách team bạn dùng AI. 🤖',
  lines=['Từ Cision State of the Media 2026 (1.800+ nhà báo):', '', '50% → tin giả là thách thức lớn nhất', '49% → thiếu nguồn lực', '62% → LinkedIn là nền tảng làm việc số 1', '53% → phản đối người làm PR dùng AI (21% ủng hộ)', '84% → sẵn lòng nhận email giới thiệu, kể cả khi chưa có tin', '', 'Tóm lại: dữ kiện kiểm chứng được, nội dung dùng ngay được, pitch có tính người.'],
  li_hook='53% nhà báo phản đối người làm PR sử dụng AI. Chỉ 21% ủng hộ.\nĐó là một trong sáu con số từ báo cáo Cision 2026 đáng chia sẻ với team của bạn.',
  li_body=['Cision khảo sát hơn 1.800 nhà báo cho báo cáo State of the Media 2026. Vài phát hiện quan trọng với bất kỳ ai gửi tin tới toà soạn:'],
  li_points=['50% cho rằng tin giả là thách thức lớn nhất, nhỉnh hơn tình trạng thiếu nguồn lực (49%).', '62% dùng LinkedIn cho công việc, nhiều nhất, trước Instagram (54%) và Facebook (53%).', 'Về AI, điều họ lo ngại là spam, bài viết kém chất lượng và thiếu cá nhân hoá, không phải bản thân công cụ.', '84% cho rằng cách tốt nhất để bắt đầu mối quan hệ là một email giới thiệu đơn giản, kể cả khi chưa có câu chuyện.'],
  li_close='Nguyên tắc của chúng tôi: dùng AI để nháp, không dùng để bịa dữ kiện hay trích dẫn, và làm cho mọi con số trong thông cáo dễ kiểm chứng. Con số nào khiến bạn bất ngờ nhất?',
  fb='Nhà báo năm 2026 đang đối mặt với điều gì? Sáu con số từ khảo sát hơn 1.800 nhà báo 👇')),

# 7 ── W3Mon EDU carousel: press kit
dict(slot='W3Mon', pillar='EDU', format='carousel', slug='checklist-press-kit-bien-tap-vien-mo',
 title='Checklist press kit mà biên tập viên thật sự mở', cta='Lưu lại làm checklist press kit', src=['CI26'], tags=['#presskit', '#PRtips'],
 slides=[
  dict(t='cover', tag='checklist pr', title='checklist press kit biên tập viên *thật sự mở*', sub='một đường link, không phải chín tệp đính kèm'),
  dict(t='stat', big='47%', label='muốn *dữ liệu thuyết phục* trong pitch', body='Đưa số liệu vào fact sheet, ghi nguồn ngay cạnh từng con số.', src=CI26),
  dict(t='stat', big='45%', label='muốn *tin embargo hoặc tiếp cận sớm*', body='Nếu câu chuyện chờ được, hãy cho nhà báo chủ chốt thời gian. Ghi rõ ngày, giờ và múi giờ embargo.', src=CI26),
  dict(t='list', title='những thứ *bắt buộc*', items=['Thông cáo dạng văn bản (kèm link trang đăng)', '3–5 ảnh độ phân giải cao có chú thích & ghi nguồn', 'File logo: màu + trắng, PNG/SVG', 'Fact sheet: số liệu, ngày tháng, nguồn', 'Tiểu sử + ảnh người phát ngôn', 'Đầu mối nghe máy được ngay hôm đó']),
  dict(t='point', title='làm cho *phù hợp địa phương*', body='Ở Việt Nam, chuẩn bị fact sheet và chú thích ảnh bằng **tiếng Việt có dấu đầy đủ** (thêm tiếng Anh nếu gửi báo kinh tế tiếng Anh). Ghi giờ embargo theo **giờ Việt Nam (GMT+7)** và tránh gửi sát kỳ nghỉ Tết.'),
  dict(t='compare', title='thứ được *mở*', left=dict(h='bị bỏ qua', items=['9 tệp đính kèm, 40 MB', 'IMG_2031.jpg', 'Logo dán trong file Word']), right=dict(h='được mở', items=['Một link thư mục', 'ra-mat_anh1_nguon.jpg', 'Logo PNG + SVG'])),
  dict(t='cta', title='làm một lần, *cập nhật mỗi lần ra mắt*', items=['Một thư mục dùng lâu dài', 'Thư mục con theo ngày cho mỗi thông báo', 'Kiểm tra mọi link trước khi gửi'], sources=[CI26]),
 ],
 cap=dict(
  hook='Checklist press kit mà biên tập viên thật sự mở (gợi ý: một đường link, không phải chín tệp đính kèm). 📁',
  lines=['Khảo sát Cision 2026 với 1.800+ nhà báo:', '• 47% muốn dữ liệu thuyết phục trong pitch', '• 45% muốn tin embargo hoặc tiếp cận sớm', '', 'Press kit của bạn:', '✓ Thông cáo dạng văn bản + link', '✓ 3–5 ảnh độ phân giải cao có chú thích', '✓ File logo (PNG + SVG)', '✓ Fact sheet có nguồn', '✓ Tiểu sử + ảnh người phát ngôn', '✓ Đầu mối nghe máy được'],
  li_hook='47% nhà báo muốn dữ liệu thuyết phục trong pitch. 45% muốn tin embargo hoặc tiếp cận sớm.\nMột press kit tốt đáp ứng cả hai trước khi ai đó phải hỏi.',
  li_body=['Các con số trên đến từ Cision State of the Media 2026 (1.800+ nhà báo). Thế nhưng nhiều press kit vẫn là một đống tệp đính kèm tên IMG_2031.jpg.', 'Cấu trúc chúng tôi đề xuất:'],
  li_points=['Một link thư mục thay cho tệp đính kèm, gồm phần dùng lâu dài và thư mục con theo ngày cho mỗi thông báo.', 'Thông cáo dạng văn bản và link tới trang đăng.', '3–5 ảnh độ phân giải cao có chú thích và ghi nguồn, kèm file logo PNG và SVG.', 'Fact sheet có nguồn bên cạnh mỗi con số.', 'Tiểu sử, ảnh người phát ngôn và đầu mối liên hệ được ngay hôm đó. Nếu có embargo, ghi rõ ngày, giờ và GMT+7.'],
  li_close='Checklist đầy đủ nằm trong file PDF phía trên. Lưu lại cho lần ra mắt tiếp theo.',
  fb='Trước lần ra mắt tiếp theo, hãy kiểm tra press kit của bạn với checklist này, được xây dựng từ điều nhà báo nói họ cần 👇')),

# 8 ── W3Wed VIRAL carousel: từ điển PR
dict(slot='W3Wed', pillar='VIRAL', format='carousel', slug='tu-dien-thuat-ngu-pr',
 title='Từ điển thuật ngữ PR: điều bạn viết vs điều biên tập viên đọc', cta='Tag đồng nghiệp vẫn hay viết "cộng hưởng"', src=['CI'], tags=['#PRlife', '#copywriting'],
 slides=[
  dict(t='cover', tag='điều biên tập viên thật sự đọc', title='từ điển *thuật ngữ PR*', sub='đừng giận nhé. chỉ một chút thôi.'),
  dict(t='compare', title='bạn viết / *họ đọc*', left=dict(h='bạn viết', items=['"đơn vị tiên phong hàng đầu"', '"giải pháp đột phá"', '"trân trọng thông báo"']), right=dict(h='biên tập viên đọc', items=['"bằng chứng đâu?"', '"rốt cuộc nó làm gì?"', '"bỏ qua, đọc đoạn hai"'])),
  dict(t='compare', title='bạn viết / *họ đọc*', left=dict(h='bạn viết', items=['"hợp tác chiến lược, cộng hưởng sức mạnh"', '"thay đổi cuộc chơi"', '"nâng tầm vị thế"']), right=dict(h='biên tập viên đọc', items=['"hai logo, không có tin"', '"cuộc chơi nào?"', '"nâng bao nhiêu, đo thế nào?"'])),
  dict(t='stat', big='72%', label='nhà báo coi thông cáo là *nguồn hữu ích nhất* từ PR', body='Hữu ích nghĩa là dùng được. Thuật ngữ sáo rỗng là thứ bị xoá đầu tiên.', src='Cision, State of the Media 2025'),
  dict(t='list', title='thay tính từ bằng *dữ kiện*', items=['"hàng đầu" → "1.200 phòng khám đang dùng"', '"đột phá" → nó làm gì, trong một câu', '"thay đổi cuộc chơi" → trước và sau, bằng con số', '"trân trọng thông báo" → thông báo luôn']),
  dict(t='cta', title='nhà báo không *trích được* thì cắt', items=['Tìm mọi tính từ trong bản nháp', 'Thay bằng con số hoặc ví dụ', 'Đọc to phần sapo'], sources=['Cision, State of the Media 2025']),
 ],
 cap=dict(
  hook='Từ điển thuật ngữ PR: điều bạn viết vs điều biên tập viên thật sự đọc. 😅',
  lines=['"đơn vị tiên phong hàng đầu" → bằng chứng đâu?', '"giải pháp đột phá" → rốt cuộc nó làm gì?', '"trân trọng thông báo" → bỏ qua, đọc đoạn hai', '"cộng hưởng sức mạnh" → hai logo, không có tin', '"thay đổi cuộc chơi" → cuộc chơi nào?', '', 'Thay mỗi tính từ bằng một dữ kiện.', '', 'Năm nay bạn đã viết cụm nào rồi? 👇'],
  ig_cta='Tag đồng nghiệp vẫn hay viết "cộng hưởng". Link ở bio.',
  li_hook='"Hàng đầu", "đột phá", "thay đổi cuộc chơi".\nMỗi cụm từ này khiến thông cáo khó được nhà báo sử dụng hơn.',
  li_body=['72% nhà báo vẫn coi thông cáo báo chí là nguồn hữu ích nhất từ đội ngũ PR (Cision, State of the Media 2025). Hữu ích nghĩa là dùng được: câu chữ có thể trích dẫn mà không phải đoán ý.', 'Một lượt biên tập loại bỏ phần lớn thuật ngữ sáo rỗng:'],
  li_points=['Tìm các tính từ và từ ngữ so sánh cao nhất trong bản nháp.', 'Thay mỗi từ bằng một con số, loại khách hàng hoặc ví dụ cụ thể.', 'Thay "trân trọng thông báo" bằng chính nội dung thông báo.', 'Đọc to phần sapo. Nếu nghe như brochure, hãy viết lại.'],
  li_close='Cụm từ nào bạn muốn cấm trong mọi thông cáo năm 2027?',
  fb='Chúng tôi "dịch" thuật ngữ PR quen thuộc sang điều biên tập viên thật sự đọc 😅 Team bạn hay dùng cụm nào nhất?')),

# 9 ── W3Fri PROMO single: tính năng
dict(slot='W3Fri', pillar='PROMO', format='single', slug='mot-thong-cao-ba-lop-tiep-can',
 title='Một thông cáo, ba lớp tiếp cận', cta='Xem các gói qua link', src=['SERVICE', 'PRICE'], tags=['#thongcaobaochi', '#VRITIMES'],
 slides=[dict(t='promo', tag='vritimes hoạt động thế nào', title='một thông cáo. *ba* nơi làm việc cho bạn.',
   items=['**Mạng lưới báo chí**: số bài đăng đảm bảo cho mỗi thông cáo (theo gói)', '**Trang thông cáo** có backlink về website của bạn', '**Kênh mạng xã hội VRITIMES** + báo cáo sau phân phối'],
   price='các gói & giá mới nhất — xem link', src='vritimes.com/vn/service', ribbon=True)],
 cap=dict(
  hook='Một thông cáo báo chí, ba nơi tiếp tục làm việc cho doanh nghiệp của bạn. 💙',
  lines=['Với VRITIMES, một thông cáo được đưa tới:', '', '1️⃣ Mạng lưới báo chí của chúng tôi: số bài đăng đảm bảo cho mỗi thông cáo (theo gói)', '2️⃣ Trang thông cáo của bạn, có backlink về website', '3️⃣ Kênh mạng xã hội VRITIMES, kèm báo cáo sau phân phối', '', 'Viết, gửi và theo dõi trong một dashboard.'],
  ig_cta='Xem các gói và giá mới nhất qua link ở bio.',
  li_hook='Một thông cáo báo chí không nên biến mất sau ngày phát hành.\nĐây là ba nơi một thông cáo trên VRITIMES tiếp tục phát huy.',
  li_body=['VRITIMES là nền tảng phân phối thông cáo báo chí dành cho startup và doanh nghiệp nhỏ và vừa: tạo, phân phối và xem báo cáo trong một dashboard. Mỗi thông cáo hoạt động trên ba lớp:'],
  li_points=['Earned: số bài đăng đảm bảo trên mạng lưới báo chí của chúng tôi (theo gói).', 'Owned: trang thông cáo có backlink về website của bạn.', 'Shared: thông cáo được chia sẻ trên các kênh mạng xã hội của VRITIMES, sau đó bạn nhận báo cáo sau phân phối để trình bày với sếp hoặc khách hàng.'],
  li_close='Chi tiết các gói và giá mới nhất có trên trang bảng giá. Chúng tôi không ghi con số trong bài đăng vì gói có thể thay đổi; link luôn hiển thị phiên bản mới nhất.',
  fb='Một thông cáo báo chí, ba lớp tiếp cận: mạng lưới báo chí, trang thông cáo có backlink và kênh mạng xã hội VRITIMES. Xem cách hoạt động 👇')),

# 10 ── W4Mon EDU carousel: 3 mẫu
dict(slot='W4Mon', pillar='EDU', format='carousel', slug='mau-thong-cao-goi-von-hop-tac-ra-mat',
 title='Gọi vốn, hợp tác, ra mắt sản phẩm: mỗi thông cáo cần có gì', cta='Lưu lại ba mẫu này', src=['CI26', 'HN'], tags=['#thongcaobaochi', '#startupvietnam'],
 slides=[
  dict(t='cover', tag='mẫu thông cáo', title='3 thông báo, *3 mẫu*', sub='gọi vốn · hợp tác · ra mắt'),
  dict(t='point', n='01', title='gọi vốn', body='Số tiền, vòng gọi vốn, nhà đầu tư dẫn dắt (nếu công bố), **tiền dùng vào việc gì, bằng con số**, và một trích dẫn về "vì sao là lúc này".', ex='"Startup nông nghiệp Cần Thơ gọi vốn 50 tỷ đồng, đưa kho lạnh tới 200 hợp tác xã trồng xoài"', exlab='tiêu đề'),
  dict(t='point', n='02', title='hợp tác', body='Ai làm gì cho ai, **khách hàng được thay đổi điều gì**, ở đâu, từ khi nào. Mỗi bên một trích dẫn có nội dung, không phải hai lời cảm ơn.', ex='"Chuỗi nhà thuốc và ứng dụng giao hàng giao thuốc theo đơn trong 2 giờ tại 15 tỉnh từ tháng 3"', exlab='tiêu đề'),
  dict(t='point', n='03', title='ra mắt sản phẩm', body='Vấn đề → sản phẩm → **giá & nơi bán** → bằng chứng (kết quả thử nghiệm) → hình ảnh.', ex='"Thương hiệu nước mắm Phú Quốc ra mắt chai 39.000 đồng tại 2.000 cửa hàng sau 3 tháng bán thử"', exlab='tiêu đề'),
  dict(t='stat', big='47%', label='nhà báo muốn *dữ liệu thuyết phục* trong pitch', body='45% muốn tin embargo hoặc tiếp cận sớm. Với thông báo lớn, hãy dành embargo cho các báo chủ chốt.', src=CI26),
  dict(t='list', title='thêm *giá trị tin tức thứ hai*', items=['**Quy mô**: bao nhiêu khách hàng, cửa hàng, việc làm', '**Liên quan**: vì sao quan trọng ở đây', '**Bất ngờ**: kết quả không ai ngờ', '**Tiếp nối**: gắn với xu hướng đang được đưa tin'], src=HN),
  dict(t='cta', title='cùng khung, *nội dung bắt buộc khác*', items=['Gọi vốn → dùng vốn ra sao, bằng con số', 'Hợp tác → khách hàng được gì', 'Ra mắt → giá, ngày, nơi mua'], sources=[CI26, HN]),
 ],
 cap=dict(
  hook='Gọi vốn, hợp tác hay ra mắt sản phẩm? Mỗi loại thông cáo cần những thứ khác nhau. 3 mẫu bên trong. 📋',
  lines=['01 Gọi vốn: số tiền, vòng, nhà đầu tư, dùng vốn ra sao bằng con số, vì sao là lúc này', '02 Hợp tác: ai làm gì cho ai, khách hàng được thay đổi điều gì', '03 Ra mắt: vấn đề → sản phẩm → giá & nơi bán → bằng chứng → hình ảnh', '', '47% nhà báo muốn dữ liệu thuyết phục trong pitch; 45% muốn tin embargo hoặc tiếp cận sớm (Cision, 2026).', '', 'Sau đó thêm giá trị tin tức thứ hai: quy mô, liên quan, bất ngờ hoặc tiếp nối.'],
  li_hook='Thông cáo gọi vốn, hợp tác và ra mắt sản phẩm trông giống nhau. Biên tập viên đánh giá chúng theo những tiêu chí khác nhau.\nBa mẫu, kèm những thứ bắt buộc của từng loại.',
  li_body=['Cision State of the Media 2026 cho thấy 47% nhà báo muốn dữ liệu thuyết phục trong pitch và 45% muốn tin embargo hoặc tiếp cận sớm. "Dữ liệu" là gì thì tuỳ loại thông báo:'],
  li_points=['Gọi vốn: số tiền, vòng, nhà đầu tư dẫn dắt nếu công bố, và tiền sẽ làm được gì bằng con số (tuyển dụng, thị trường, công suất). "Để tăng tốc phát triển" không phải là kế hoạch sử dụng vốn.', 'Hợp tác: ai làm gì cho ai và khách hàng được thay đổi điều gì, kèm thời gian và địa bàn. Mỗi bên một trích dẫn có nội dung.', 'Ra mắt: vấn đề, sản phẩm, giá và nơi bán, bằng chứng ban đầu, hình ảnh.', 'Với cả ba, hãy thêm giá trị tin tức thứ hai (Harcup & O\'Neill): quy mô, liên quan, bất ngờ hoặc tiếp nối.'],
  li_close='Trong ba loại này, team bạn công bố loại nào thường xuyên nhất?',
  fb='Ba loại thông báo, ba mẫu khác nhau. Lưu lại trước khi viết thông cáo tiếp theo 👇')),

# 11 ── W4Wed FUN single: boilerplate
dict(slot='W4Wed', pillar='FUN', format='single', slug='nguon-goc-tu-boilerplate',
 title='Nguồn gốc của từ "boilerplate"', cta='Chia sẻ cho người viết phần giới thiệu doanh nghiệp', src=['MW'], tags=['#FunFact', '#lichsuPR'],
 slides=[dict(t='single_stat', tag='fun fact', pre='"boilerplate" trong thông cáo được đặt theo *tấm thép nồi hơi*', tsize=56, big='1893', bsize=250,
   label='lần đầu dùng theo nghĩa *báo chí*', body='Các hãng cung cấp tin gửi bài in sẵn tới báo nhỏ bằng tấm kim loại trông như thép làm nồi hơi. Ngày nay: đoạn "Về chúng tôi" mà nhà báo sao chép nguyên văn.', src='Merriam-Webster, "boilerplate"')],
 cap=dict(
  hook='Fun fact: "boilerplate" ở cuối thông cáo báo chí được đặt tên theo tấm thép làm nồi hơi. 🚂',
  lines=['Trước thời máy tính, các hãng cung cấp tin gửi bài in sẵn tới những tờ báo nhỏ (thường là báo tuần) dưới dạng tấm kim loại.', 'Thợ in gọi chúng là "boiler plates" vì trông giống tấm thép dùng để làm nồi hơi.', 'Lần đầu dùng theo nghĩa này: năm 1893 (Merriam-Webster).', '', 'Ngày nay: 3 câu "Về chúng tôi" mà nhà báo chép nguyên văn. Nên cập nhật mỗi quý.'],
  li_hook='Phần "boilerplate" cuối mỗi thông cáo báo chí được đặt tên theo tấm thép làm nồi hơi.\nMột mẩu lịch sử nhỏ, và lời nhắc cập nhật phần của bạn.',
  li_body=['Theo Merriam-Webster, nghĩa báo chí của "boilerplate" có từ năm 1893: nội dung do hãng tin cung cấp, gửi tới các tờ báo (phần lớn là báo tuần) dưới dạng bản in kim loại. Thợ in đặt tên theo tấm thép dùng để chế tạo nồi hơi.', 'Dần dần từ này chỉ mọi đoạn văn bản chuẩn được dùng lặp lại. Trong thông cáo báo chí, đó là đoạn nhà báo sao chép mà không sửa, nên càng đáng được chăm chút:'],
  li_points=['Bạn là ai và làm gì, trong một câu.', 'Từ khi nào, ở đâu, quy mô ra sao (khách hàng, đội ngũ, thị trường) bằng con số có thể kiểm chứng.', 'Đường link chính thức, không có câu quảng cáo mà nhà báo phải cắt bỏ.'],
  li_close='Lần gần nhất doanh nghiệp bạn cập nhật phần giới thiệu là khi nào?',
  fb='Fun fact cho người làm PR: "boilerplate" bắt nguồn từ bản in thế kỷ 19 trông giống tấm thép làm nồi hơi 🚂')),

# 12 ── W4Fri PROMO single: tin khai xuân
dict(slot='W4Fri', pillar='PROMO', format='single', slug='chuan-bi-tin-khai-xuan-truoc-ky-nghi-tet',
 title='Chuẩn bị tin khai xuân trước kỳ nghỉ Tết', cta='Xem giá mới nhất qua link', src=['PRICE'], tags=['#thongcaobaochi', '#VRITIMES'],
 slides=[dict(t='promo', tag='trước tết đinh mùi', title='chuẩn bị *tin khai xuân* trước kỳ nghỉ Tết', tsize=100,
   items=['**Tự làm**: lập danh sách, tìm email, viết từng pitch, nhắc lại', '**VRITIMES**: viết một lần → chọn gói → đăng tải → báo cáo', 'Số bài đăng đảm bảo cho mỗi thông cáo (theo gói)'],
   price='giá mới nhất — xem link', src=SRC_PRICE, ribbon=True)],
 cap=dict(
  hook='Mùng 1 Tết là thứ Bảy 6/2. Tin khai xuân của bạn đã sẵn sàng, hay sẽ phải soạn sau kỳ nghỉ? 🧧',
  lines=['Khối công chức nghỉ Tết từ 4/2 đến hết 10/2/2027. Doanh nghiệp có lịch riêng, nhưng nhịp làm việc chung sẽ chậm lại.', 'Đội ngũ chuẩn bị xong thông cáo trước Tết có thể gửi ngay khi toà soạn trở lại.', '', 'Tự làm: lập danh sách, tìm email, viết từng pitch, nhắc lại.', 'Với VRITIMES: viết một lần → chọn gói → đăng tải → báo cáo.', '', 'Các gói & giá mới nhất: link ở bio.'],
  ig_cta='Xem các gói và giá mới nhất qua link ở bio.',
  li_hook='Mùng 1 Tết Đinh Mùi rơi vào thứ Bảy, 6/2/2027.\nNếu bạn có tin cho đầu năm, tuần này là lúc chuẩn bị xong thông cáo.',
  li_body=['Khối cán bộ, công chức nghỉ Tết từ 4/2 đến hết 10/2/2027; doanh nghiệp tự chọn lịch nghỉ. Sau kỳ nghỉ, hộp thư toà soạn đầy trở lại rất nhanh. Chuẩn bị xong trước Tết giúp tin khai xuân của bạn được gửi đi sớm.', 'So sánh thẳng thắn hai cách làm:'],
  li_points=['Tự làm: xây dựng và kiểm tra danh sách báo chí, tìm đúng email, viết và điều chỉnh từng pitch, nhắc lại, rồi tự theo dõi kết quả đăng.', 'VRITIMES: viết thông cáo một lần, chọn gói, nhận số bài đăng đảm bảo trên mạng lưới báo chí (theo gói), trang thông cáo có backlink và báo cáo sau phân phối.', 'Cả hai cách đều hiệu quả nhất khi câu chuyện có giá trị tin tức. Phân phối giúp tiết kiệm thời gian, không thay thế được bản thân câu chuyện.'],
  li_close='Chúng tôi không ghi giá trong bài đăng vì các gói có thể thay đổi. Trang bảng giá luôn hiển thị phiên bản mới nhất.',
  fb='Tết Đinh Mùi đã rất gần. Chuẩn bị sẵn tin khai xuân ngay từ bây giờ để gửi đi sớm sau kỳ nghỉ 🧧')),
]
