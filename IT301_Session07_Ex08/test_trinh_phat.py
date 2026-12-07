from trinh_phat import Player


def make_player(codes=("ZM001", "ZM002", "ZM003")):
    player = Player()
    for code in codes:
        player.add_last(code)
    return player


def test_play_first_and_empty_playlist():
    player = make_player()
    assert player.play_first() == "Đang phát: ZM001"

    empty = Player()
    assert empty.play_first() == "Danh sách phát đang trống."
    assert empty.current is None


def test_next_song_moves_forward_and_stops_at_last():
    player = make_player()
    assert player.play_first() == "Đang phát: ZM001"
    assert player.next_song() == "Đang phát: ZM002"
    assert player.next_song() == "Đang phát: ZM003"
    assert player.next_song() == "Đã ở bài cuối, không thể chuyển tiếp."
    assert player.current.value == "ZM003"


def test_prev_song_moves_backward_and_stops_at_first():
    player = make_player()
    player.play_first()
    player.next_song()
    assert player.prev_song() == "Đang phát: ZM001"
    assert player.prev_song() == "Đã ở bài đầu, không thể lùi."
    assert player.current.value == "ZM001"


def test_navigation_before_playing():
    player = make_player()
    assert player.next_song() == "Chưa phát bài nào."
    assert player.prev_song() == "Chưa phát bài nào."
    assert player.current is None


def test_full_navigation_sequence():
    player = make_player()
    results = [
        player.play_first(),
        player.next_song(),
        player.prev_song(),
        player.prev_song(),
        player.next_song(),
        player.next_song(),
        player.next_song(),
        player.next_song(),
    ]
    assert results == [
        "Đang phát: ZM001",
        "Đang phát: ZM002",
        "Đang phát: ZM001",
        "Đã ở bài đầu, không thể lùi.",
        "Đang phát: ZM002",
        "Đang phát: ZM003",
        "Đã ở bài cuối, không thể chuyển tiếp.",
        "Đã ở bài cuối, không thể chuyển tiếp.",
    ]
    assert player.current.value == "ZM003"
