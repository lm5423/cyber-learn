from app import get_level, mark_quiz, update_progress, progress_stats, modules

def reset_progress(): #puts progress back to start before each test
    progress_stats.update({"xp": 0, "unlocked": [1], "passed": []})

def test_marking(): #checks xp is converted to the correct level
    assert get_level(0) == 1
    assert get_level(50) == 2

def test_unlock(): #checks passing a module unlocks the next one
    update_progress(1,4,4)
    assert 2 in progress_stats["unlocked"]