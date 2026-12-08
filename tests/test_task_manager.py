import pytest

from modules.task_manager import (
    add_task,
    view_tasks,
    search_task,
    update_task,
    delete_task,
    mark_completed
)


@pytest.fixture
def sample_task(monkeypatch, tmp_path):
    import modules.storage as storage

    test_file = tmp_path / "test_tasks.csv"

    monkeypatch.setattr(storage, "FILE_PATH", str(test_file))

    task = add_task(
        "Learn Python",
        "Study",
        "High",
        "2026-12-15"
    )

    return task


def test_add_task(sample_task):
    assert sample_task["task_name"] == "Learn Python"
    assert sample_task["status"] == "Pending"


def test_view_tasks(sample_task):
    tasks = view_tasks()

    assert len(tasks) == 1
    assert tasks[0]["task_name"] == "Learn Python"


def test_search_task(sample_task):
    task = search_task(sample_task["task_id"])

    assert task is not None
    assert task["task_name"] == "Learn Python"


def test_update_task(sample_task):
    result = update_task(sample_task["task_id"], priority="Medium")

    assert result is True
    assert search_task(sample_task["task_id"])["priority"] == "Medium"


def test_mark_completed(sample_task):
    result = mark_completed(sample_task["task_id"])

    assert result is True
    assert search_task(sample_task["task_id"])["status"] == "Completed"


def test_delete_task(sample_task):
    result = delete_task(sample_task["task_id"])

    assert result is True
    assert search_task(sample_task["task_id"]) is None


def test_invalid_task_name(sample_task):
    with pytest.raises(ValueError):
        add_task("", "Study", "High", "2026-12-15")


def test_invalid_category(sample_task):
    with pytest.raises(ValueError):
        add_task("Learn Python", "Gaming", "High", "2026-12-15")


def test_invalid_priority(sample_task):
    with pytest.raises(ValueError):
        add_task("Learn Python", "Study", "Urgent", "2026-12-15")


def test_invalid_deadline(sample_task):
    with pytest.raises(ValueError):
        add_task("Learn Python", "Study", "High", "15-12-2026")


def test_invalid_status(sample_task):
    with pytest.raises(ValueError):
        update_task(sample_task["task_id"], status="Started")


def test_search_nonexistent_task(sample_task):
    assert search_task("999") is None


def test_update_nonexistent_task(sample_task):
    assert update_task("999", priority="High") is False


def test_delete_nonexistent_task(sample_task):
    assert delete_task("999") is False