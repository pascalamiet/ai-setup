MAIN  = slides
BUILD = build
FLAGS = -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=$(BUILD)
# Copy the finished PDF from build/ to the project root after every successful run.
COPY  = cp $(BUILD)/$(MAIN).pdf $(MAIN).pdf
OPEN  = $(shell command -v xdg-open 2>/dev/null || echo open)

.PHONY: all watch open clean distclean

## Compile once; auxiliary files go to build/, slides.pdf to the project root
all:
	@mkdir -p $(BUILD)
	latexmk $(FLAGS) $(MAIN).tex
	@$(COPY)

## Recompile automatically on save (Ctrl-C to stop)
watch:
	@mkdir -p $(BUILD)
	latexmk $(FLAGS) -pvc -view=none -e '$$success_cmd = "$(COPY)"' $(MAIN).tex

## Compile and open the PDF (xdg-open on Linux, open on macOS)
open: all
	$(OPEN) $(MAIN).pdf

## Remove the build folder, keeping slides.pdf
clean:
	rm -rf $(BUILD)

## Remove the build folder and the compiled slides.pdf
distclean: clean
	rm -f $(MAIN).pdf
