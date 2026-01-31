import time

from perception.perception import PerceptionLayer
from cognition.cognition import CognitionLayer
from alignment.alignment import AlignmentLayer
from execution.executor import ExecutionLayer
from feedback.feedback import FeedbackLoop


def main():
    print("=== AI Agent MVP started (Windows) ===")

    perception = PerceptionLayer()
    cognition = CognitionLayer()
    alignment = AlignmentLayer()
    execution = ExecutionLayer()
    feedback = FeedbackLoop()

    cognition_state = None

    while True:
        try:
            # 1. 感知
            p = perception.perceive()
            print("[Perception]", p)

            # 2. 认知（MVP：允许每一轮都 think）
            cognition_state = cognition.think(p, cognition_state)
            print("[Cognition]", cognition_state)

            # 3. 对齐
            align = alignment.align(cognition_state)
            print("[Alignment]", align)

            # 4. 执行（MVP：只打印，不动系统）
            result = execution.execute(align)
            print("[Execution]", result)

            # 5. 反馈
            success = feedback.wait_and_check()
            cognition_state = feedback.update(cognition_state, success)
            print("[Feedback] success =", success)

            print("-" * 40)
            time.sleep(1)  # Windows 必须节流

        except KeyboardInterrupt:
            print("\nAgent stopped by user.")
            break
        except Exception as e:
            print("[ERROR]", e)
            time.sleep(1)


if __name__ == "__main__":
    main()
