# src/dinterface/iam_handwriting_db.py

import cv2
import os
from collections import Counter
import numpy as np # <-- เพิ่มการ import numpy

def convert_to_gan_reading_format_save(input_dir, output_dir, target_size, bucket_size):
    """
    Convert iamDB dataset to "GAN format"
    ... (ส่วน Docstring เหมือนเดิม) ...
    """

    h, w, _ = target_size
    valid_samples = 0
    transcription_lengths = []

    # สร้างโฟลเดอร์ Output ใหม่สำหรับข้อมูลที่ผ่าน Preprocessing
    # เพื่อไม่ให้ทับข้อมูลเดิม ทำให้เปรียบเทียบผลได้
    preprocessed_output_dir = output_dir.rstrip('/') + '-preprocessed/'
    if not os.path.exists(preprocessed_output_dir):
        for i in range(bucket_size):
            os.makedirs(preprocessed_output_dir + str(i + 1) + '/')

    # ... (โค้ดส่วนที่เหลือจนถึง for loop เหมือนเดิม) ...

    # (3) process/ filter images along its respective transcriptions
    for idx, file in enumerate(listOfFiles):

        if file.endswith(".png"):

            # print(file) # อาจจะ comment out ไว้เพื่อไม่ให้แสดงผลเยอะเกินไป
            # get file name and its corresponding transcription
            img_nm = os.path.basename(file)
            transcription = transcriptions[img_nm]

            # filter samples with chars other a-zA-Z
            if transcription.isalpha() and len(transcription) > 0:
                len_word = len(transcription)

                # read image (grayscale mode)
                img = cv2.imread(os.path.join(input_dir, file), 0)

                try:
                    # =================================================================
                    # ===== START: โค้ด Preprocessing ที่เพิ่มเข้ามา =====================
                    # =================================================================

                    # สร้าง Kernel สำหรับ Morphological Operations
                    # ขนาด (2,2) เป็นค่าเริ่มต้นที่ดี ลองปรับเปลี่ยนได้ถ้าผลยังไม่ดีพอ
                    kernel = np.ones((2,2), np.uint8)

                    # ทำ Morphological Closing (Dilation -> Erosion)
                    # เพื่อเชื่อมต่อส่วนที่ขาดของตัวอักษร
                    processed_img = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel)

                    # =================================================================
                    # ===== END: โค้ด Preprocessing ที่เพิ่มเข้ามา =======================
                    # =================================================================

                    # ใช้ processed_img แทน img เดิมในการ resize
                    resized_img = cv2.resize(processed_img, (int(h / 2) * len_word, h))

                    # compute transcription length and save to corresponding output bucket
                    transcription_length = len(transcription)

                    # เปลี่ยน path ที่จะ save ไปยังโฟลเดอร์ใหม่
                    output_bucket = preprocessed_output_dir + str(transcription_length) + '/'
                    # print(output_bucket) # อาจจะ comment out ไว้

                    if transcription_length <= bucket_size:
                        # Save ภาพที่ผ่านการประมวลผลแล้ว
                        cv2.imwrite(os.path.join(output_bucket, img_nm), resized_img)
                        # Save ไฟล์ข้อความ (.txt) เหมือนเดิม
                        with open(os.path.join(output_bucket, os.path.splitext(img_nm)[0] + '.txt'), 'w',
                                  encoding="utf8") as fo:
                            fo.write(transcription)

                        valid_samples += 1
                        transcription_lengths.append(transcription_length)
                except Exception as e: # แก้ไขให้จับ error ได้ดีขึ้น
                    print(f'error at: {file} with error: {e}')

    # (4) compute meta data (such as transcription-lenght distribution across iamDB words)
    print('size of valid iamDB words: {}'.format(valid_samples))
    print(Counter(transcription_lengths))
