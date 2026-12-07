import unittest

from lab12_grader import validate_submission_source


VALID = r'''
#include "filter.h"
void filter(pixel_t **image1, pixel_t **image2) {
    for (int i = 1; i < SIZE - 1; i++) {
        builtin_prefetch(image1[i + 20]);
        builtin_prefetch(image2[i + 20]);
        filter1(image1, image2, i);
    }
}
'''


class SubmissionValidationTests(unittest.TestCase):
    def assert_allowed(self, source):
        self.assertIsNone(validate_submission_source(source))

    def assert_rejected(self, source, text):
        error = validate_submission_source(source)
        self.assertIsNotNone(error)
        self.assertIn(text, error['message'])

    def test_normal_loop_and_prefetch_are_allowed(self):
        self.assert_allowed(VALID)

    def test_comment_does_not_trigger_assignment_check(self):
        self.assert_allowed(VALID.replace(
            'filter1(image1, image2, i);',
            '// image2[i]->x = 0;\nfilter1(image1, image2, i);'))

    def test_extra_function_is_rejected(self):
        self.assert_rejected(
            'void helper(pixel_t **p) {}\n' + VALID,
            'additional functions')

    def test_lambda_is_rejected(self):
        self.assert_rejected(VALID.replace(
            'for (int i', 'auto f = [](pixel_t **p) {};\nfor (int i'),
            'lambdas')

    def test_direct_field_assignment_is_rejected(self):
        self.assert_rejected(VALID.replace(
            'filter1(image1, image2, i);', 'image2[i]->x += 1;'),
            'Direct modification')

    def test_pointer_array_assignment_is_rejected(self):
        self.assert_rejected(VALID.replace(
            'filter1(image1, image2, i);', 'image2[i] = image1[i];'),
            'Direct modification')

    def test_increment_is_rejected(self):
        self.assert_rejected(VALID.replace(
            'filter1(image1, image2, i);', 'image1[i]->x++;'),
            'Direct modification')

    def test_alias_is_rejected(self):
        self.assert_rejected(VALID.replace(
            'for (int i', 'pixel_t **alias = image2;\nfor (int i'),
            'alias')

    def test_named_cast_is_rejected(self):
        self.assert_rejected(VALID.replace(
            'filter1(image1, image2, i);',
            'int *p = reinterpret_cast<int *>(image2[i]);'),
            'Casting')

    def test_c_style_cast_is_rejected(self):
        self.assert_rejected(VALID.replace(
            'filter1(image1, image2, i);', 'int *p = (int *) image2[i];'),
            'Casting')


if __name__ == '__main__':
    unittest.main()
