# Prepare a Climate Volunteer Mail Merge

## Task instruction

You are a campaign communications coordinator preparing an editable form letter for a climate volunteer enrollment campaign. Complete and configure the starter letter at `/home/ga/Documents/Climate Action Letter MM Copy.odt` using the volunteer enrollment data from `Sheet1` of `/home/ga/Documents/Mail Merge Resources/climate enrollment.ods`.

Configure the form letter with the following specifications:
- **Recipient Address Block**: Position the recipient address block aligned with the text body, approximately 1.16 inches from the top of the page. Format the address block across three lines:
  1. Recipient title, first name, and last name (`<Title> <First Name> <Last Name>`)
  2. Street address (`<Address Line 1>`)
  3. City (`<City>`)
  Ensure the recipient's first name renders properly without duplicate surname fields, and exclude company names, postal/ZIP codes, and extra blank lines between the name and street address.
- **Date**: Place a dynamic date field on the line immediately above the salutation, aligned to the right margin, and format it using a long date format (e.g., Month Day, Year).
- **Salutation**: Set the salutation to `Dear <Title> <Last Name>,` linked to the data source fields. Ensure all text in the salutation uses uniform black font color, and remove any leftover sample salutation lines.
- **Body Placeholders**: Replace all bracketed placeholders throughout the body paragraphs with their corresponding data source fields—specifically `[degree]` in the first paragraph, `[Group Name]` and `[Group Theme]` in the second paragraph, `[Group Chair]` in the third paragraph, and `[Member Code]` in the fourth paragraph—removing the brackets so only the merged fields remain.
- **Proofreading**: Correct the typo in the third paragraph, replacing "goup" with "group" in the sentence introducing the committee chair.

Verify that the personalized fields populate accurately across all recipient records, and save your changes in place to `/home/ga/Documents/Climate Action Letter MM Copy.odt`.

## Outcome rubric

### 1. The form letter uses Sheet1 of /home/ga/Documents/Mail Merge Resources/climate enrollment.ods as its recipient data source.

Full credit if the form letter uses a usable connection to the specified spreadsheet and Sheet1; accept any equivalent native connection method without requiring a particular wizard state, and assess individual field mappings separately. Partial credit if the specified spreadsheet is selected but its table selection or connection remains incomplete. Zero credit if the specified spreadsheet is not selected and no usable connection to its Sheet1 is configured.

instruction.md

[7:08–7:08.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-14.webm?context=2)

### 2. The City element of the recipient address block is functionally bound to the City column in Sheet1 of /home/ga/Documents/Mail Merge Resources/climate enrollment.ods.

Full credit if the configured or applied address block has a functional City binding resolving to the corresponding recipient's City value; accept a usable preview or document binding through any equivalent native insertion method and assess block insertion separately. Partial credit if an identifiable City insertion or mapping is incomplete or incorrectly bound. Zero credit if the City element is absent or blank without a configured binding or identifiable partial mapping.

instruction.md

[7:51–7:52.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-20.webm?context=2)

### 3. The recipient address block has exactly three lines ordered as <Title> <First Name> <Last Name>, <Address Line 1>, and <City>, without company names, postal/ZIP codes, or intervening blank lines.

Full credit if the applied address block has the specified three-line structure, field order, and exclusions; accept any equivalent layout method and assess City binding and first-name correctness separately. Partial credit if an identifiable address layout is incomplete, unapplied, or violates the required structure or exclusions. Zero credit if no identifiable address layout corresponds to the required structure.

instruction.md

[8:53.75–8:54.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-36.webm?context=2)

[8:57.25–8:58.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-38.webm?context=2)

### 4. Recipient address block is inserted into the document canvas aligned with the text body and positioned approximately 1.16 inches from the top of the page

Full credit if the recipient address block is present in the document, aligned with the text body, and approximately 1.16 inches from the page top; accept any equivalent positioning method. Partial credit if the block is inserted but its vertical position deviates substantially from 1.16 inches or its alignment with the body is incorrect. Zero credit if the address block is not inserted into the document.

instruction.md

[9:44.25–9:54](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-47.webm?context=2)

### 5. The form letter contains the salutation Dear <Title> <Last Name>, with Title and Last Name supplied by functional fields linked to the enrollment data source.

Full credit if the salutation contains both correctly linked fields, the required spacing and comma, and no original placeholders; accept equivalent native insertion methods and assess color and sample-line removal separately. Partial credit if an identifiable field insertion or placeholder replacement exists but fails any full-credit requirement, including static replacement, incorrect binding, leftover placeholders, or incorrect spacing or punctuation. Zero credit if the salutation is missing or no identifiable field insertion or placeholder replacement has been achieved.

instruction.md

[11:48.25–12:01](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-70.webm?context=2)

### 6. A dynamic date field appears on the line immediately above the salutation, aligned to the right margin and displayed in a standard long date format.

Full credit if an automatically updating date field is immediately above the salutation, right-aligned, and displayed in a standard long date format; accept equivalent long-date formats and native formatting methods without requiring a historical displayed date. Partial credit if date content is present but fails any full-credit requirement, including use of Date (fixed) or static text. Zero credit if no date content is present.

instruction.md

[14:34–14:34.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-104.webm?context=2)

### 7. Personalized field population has been verified against Sheet1 for all three recipients, Ravi Kumar, Kelly Smith, and Mark Green.

Full credit if previews or an equivalent reliable check verify personalized address, salutation, and body fields against the corresponding Sheet1 rows for Ravi Kumar, Kelly Smith, and Mark Green; any verification order and final selected record are acceptable, and field configuration and correctness are assessed separately. Partial credit if populated-record checking is demonstrated but covers only some recipients or personalized fields. Zero credit if no populated-record checking is demonstrated.

instruction.md, climate enrollment.ods

[15:38–15:38.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-108.webm?context=2)

[16:08–16:08.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-110.webm?context=2)

### 8. The recipient address block's first line uses the Title, First Name, and Last Name fields from the specified enrollment source in that order, without duplicate surname content.

Full credit if the first address line uses the Title, First Name, and Last Name fields from the specified Sheet1 source and resolves to the corresponding recipient name without duplicate surnames; accept equivalent native insertion methods without requiring a deletion action or a particular selected record. Partial credit if a recognizable recipient name line is present but fails one or more full-credit requirements. Zero credit if no recognizable recipient name line is present.

instruction.md

[11:04.75–11:05.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-65.webm?context=2)

### 9. The form letter contains no leftover sample salutation lines.

Full credit if all leftover sample salutation lines are absent; no deletion action is required when none were introduced. Partial credit if only fragments of sample salutation lines remain. Zero credit if any complete sample salutation line remains.

instruction.md

[12:12.75–12:24.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-73.webm?context=2)

### 10. The body's original '[degree]' placeholder is replaced by an active mail-merge field linked to the Degree column of the specified enrollment workbook's Sheet1, with no literal placeholder text or enclosing square brackets remaining.

Full credit if the original placeholder following 'a degree in ' is replaced by the correctly linked functional Degree field without placeholder remnants or brackets; accept equivalent native insertion methods without moving the sentence to a differently numbered paragraph. Partial credit if an identifiable replacement is incomplete, static, misplaced, incorrectly bound, or leaves placeholder remnants, including removal of the placeholder without inserting the required field. Zero credit if the original placeholder remains without any identifiable replacement, or the degree sentence is deleted.

instruction.md, Climate Action Letter MM Copy.odt

[12:31.5–12:38.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-77.webm?context=2)

### 11. All text in the salutation, including its Title and Last Name fields, uses uniform black font color.

Full credit if every part of the salutation is black, including literal text, both fields, and punctuation; Automatic is acceptable when it renders black. Partial credit if the salutation fails full credit but contains some black or off-black text. Zero credit if the salutation is absent or contains neither black nor off-black text.

instruction.md

[12:40–12:40.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-80.webm?context=2)

### 12. The [Group Name] placeholder is replaced in its existing body-text location by a functional Group Name field linked to Sheet1 of the climate enrollment data source, without placeholder text or brackets.

Full credit if the correct functional Group Name field replaces the complete placeholder in the group-membership sentence; accept any equivalent native insertion method. Partial credit if an identifiable replacement is incomplete, static, misplaced, incorrectly bound, or leaves placeholder text or brackets, including removal of the placeholder without inserting the required field. Zero credit if the original placeholder remains without any identifiable replacement, or the group-membership sentence is deleted.

instruction.md, Climate Action Letter MM Copy.odt

[12:53.25–12:59.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-83.webm?context=2)

### 13. The existing [Group Theme] placeholder in the climate-issues body text is replaced by a functional Group Theme mail merge field linked to the Group Theme column on Sheet1 of the specified climate enrollment spreadsheet, with no literal placeholder text or brackets remaining.

Full credit if the correctly linked functional Group Theme field replaces the complete placeholder at its existing location; accept equivalent native insertion methods and either field-name or merged-value display. Partial credit if an identifiable replacement is incomplete, static, misplaced, incorrectly bound, or leaves placeholder remnants, including removal of the placeholder without inserting the required field. Zero credit if the original placeholder remains without any identifiable replacement, or the climate-issues sentence is deleted.

instruction.md, Climate Action Letter MM Copy.odt

[13:11–13:19.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-86.webm?context=2)

### 14. The chair-introduction sentence contains a functional Group Chair field linked to Sheet1 of the climate enrollment data source in place of [Group Chair], with no placeholder text or brackets.

Full credit if the correct functional Group Chair field replaces the complete placeholder in the chair-introduction sentence; accept equivalent native insertion methods and assess correction of goup separately. Partial credit if an identifiable replacement is incomplete, static, misplaced, incorrectly bound, or leaves placeholder text or brackets, including removal of the placeholder without inserting the required field. Zero credit if the original placeholder remains without any identifiable replacement, or the chair-introduction sentence is deleted.

instruction.md, Climate Action Letter MM Copy.odt

[13:33.5–13:44.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-90.webm?context=2)

### 15. The sentence Your member code is <Member Code>. contains a functional Member Code field linked to Sheet1 of the climate enrollment data source, with the original placeholder and brackets removed.

Full credit if the existing member-code sentence contains the correctly linked functional field in place of the entire placeholder with appropriate spacing and punctuation; accept equivalent native insertion methods without requiring paragraph movement. Partial credit if an identifiable replacement is incomplete, static, misplaced, incorrectly bound, or leaves placeholder remnants, including removal of the placeholder without inserting the required field. Zero credit if the original placeholder remains without any identifiable replacement, or the member-code sentence is deleted.

instruction.md, Climate Action Letter MM Copy.odt

[13:48.25–13:54.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-92.webm?context=2)

### 16. The word goup is corrected to group in the sentence introducing the committee chair.

Full credit if the chair-introduction sentence uses group in place of goup; assess this proofreading change independently of Group Chair field replacement and unrelated edits. Partial credit if the target word has been edited but remains misspelled. Zero credit if goup remains or the chair-introduction sentence is deleted.

instruction.md

[14:50.5–15:38](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/libreoffice-writer-using-mail-merge-chinmaya-rathore/segment-107.webm?context=2)

### 17. The prepared letter is saved in place as an editable ODT at /home/ga/Documents/Climate Action Letter MM Copy.odt.

Full credit if the prepared changes are persisted at the required path as a usable, editable ODT preserving document content and mail-merge field structure; individual letter and field correctness are assessed separately. Partial credit if the prepared editable form letter is saved at another accessible location. Zero credit if no usable saved editable form letter is available, including delivery of only flattened output or an unsaved editing session.

instruction.md
