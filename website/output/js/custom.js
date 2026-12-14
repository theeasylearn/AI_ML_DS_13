/**
 * Patel Trading Co. — Collection Search, Gallery Filter/Lightbox & Inquiry Handlers
 */
(function () {
  "use strict";

  // 1. Collection Catalogue Data (for Quick Search Modal)
  const COLLECTIONS_CATALOG = [
    { name: "Modern Sofas", url: "modern-sofas.html", tags: "sofa seating living room sectional couch upholstery" },
    { name: "Mattresses", url: "mattresses.html", tags: "mattress sleepwell king koil foam spring bed sleep" },
    { name: "Upholstery Fabrics", url: "upholstery-fabrics.html", tags: "upholstery sofa cloth reupholstery fabric swatch weave" },
    { name: "Curtain Fabrics", url: "curtain-fabrics.html", tags: "curtain cloth drapes sheer blackout window living room" },
    { name: "Wallpapers", url: "wallpapers.html", tags: "wallpaper wall covering feature wall texture pattern" },
    { name: "Window Blinds", url: "window-blinds.html", tags: "window blinds roller vertical venetian glare office" },
    { name: "Rugs", url: "rugs.html", tags: "rugs area rug carpet woven floor living room" },
    { name: "Cushions", url: "cushions.html", tags: "cushions throw pillows sofa covers accents" },
    { name: "Revolving Chairs", url: "revolving-chairs.html", tags: "revolving chair office chair desk ergonomic workspace" },
    { name: "Bedsheets", url: "bedsheets.html", tags: "bedsheets bed linen pillow covers cotton bedroom" },
    { name: "Towels", url: "towels.html", tags: "towels bath towels cotton hand towel home textiles" },
    { name: "Brands", url: "brands.html", tags: "sleepwell king koil v&j furnishings brands" },
    { name: "Shop by Space", url: "shop-by-space.html", tags: "living room bedroom workspace inspiration" },
    { name: "Showroom Gallery", url: "showroom-gallery.html", tags: "gallery displays collections photos" },
    { name: "Contact & Visit Showroom", url: "contact-us.html", tags: "victoria park bhavnagar address directions inquiry" }
  ];

  const searchOpenBtn = document.getElementById("header-search-open");
  const searchModal = document.getElementById("search-modal");
  const searchCloseBtn = document.getElementById("search-modal-close");
  const searchInput = document.getElementById("collection-search-input");
  const searchResults = document.getElementById("collection-search-results");

  function renderSearch(query) {
    if (!searchResults) return;
    const q = (query || "").trim().toLowerCase();
    const matches = q
      ? COLLECTIONS_CATALOG.filter(function (item) {
          return (
            item.name.toLowerCase().includes(q) ||
            item.tags.toLowerCase().includes(q)
          );
        })
      : COLLECTIONS_CATALOG.slice(0, 8);

    searchResults.innerHTML = "";
    if (matches.length === 0) {
      const empty = document.createElement("div");
      empty.className = "notice-box";
      empty.innerHTML =
        "<p><strong>We couldn\u2019t find a matching collection.</strong> Try another search or ask us about the product.</p>" +
        '<p style="margin-top:10px;"><a class="btn btn--primary" href="contact-us.html">Ask About a Product</a></p>';
      searchResults.appendChild(empty);
      return;
    }

    matches.forEach(function (item) {
      const a = document.createElement("a");
      a.className = "search-result-item";
      a.href = item.url;
      a.innerHTML =
        "<span><strong>" +
        item.name +
        "</strong></span><span style='color:var(--pt-teal);font-weight:700;'>Explore &rarr;</span>";
      searchResults.appendChild(a);
    });
  }

  function openSearch() {
    if (!searchModal) return;
    searchModal.classList.add("is-open");
    searchModal.setAttribute("aria-hidden", "false");
    renderSearch("");
    if (searchInput) {
      searchInput.value = "";
      searchInput.focus();
    }
  }

  function closeSearch() {
    if (!searchModal) return;
    searchModal.classList.remove("is-open");
    searchModal.setAttribute("aria-hidden", "true");
    if (searchOpenBtn) searchOpenBtn.focus();
  }

  if (searchOpenBtn) searchOpenBtn.addEventListener("click", openSearch);
  if (searchCloseBtn) searchCloseBtn.addEventListener("click", closeSearch);
  if (searchModal) {
    searchModal.addEventListener("click", function (e) {
      if (e.target === searchModal) closeSearch();
    });
  }
  if (searchInput) {
    searchInput.addEventListener("input", function () {
      renderSearch(searchInput.value);
    });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && searchModal && searchModal.classList.contains("is-open")) {
      closeSearch();
    }
  });

  // 2. Showroom Gallery Filter Pills
  const filterPills = document.querySelectorAll("[data-gallery-filter]");
  const galleryCards = document.querySelectorAll("[data-gallery-category]");
  if (filterPills.length && galleryCards.length) {
    filterPills.forEach(function (pill) {
      pill.addEventListener("click", function () {
        const target = pill.getAttribute("data-gallery-filter");
        filterPills.forEach(function (p) {
          p.classList.remove("is-active");
          p.setAttribute("aria-pressed", "false");
        });
        pill.classList.add("is-active");
        pill.setAttribute("aria-pressed", "true");

        galleryCards.forEach(function (card) {
          const cat = card.getAttribute("data-gallery-category");
          card.hidden = !(target === "all" || cat === target);
        });
      });
    });
  }

  // 3. Accessible Lightbox for Gallery & Product Images
  const lightbox = document.getElementById("gallery-lightbox");
  if (lightbox) {
    const lbImg = lightbox.querySelector(".lightbox__img");
    const lbTitle = lightbox.querySelector(".lightbox__title");
    const lbLink = lightbox.querySelector(".lightbox__cta");
    const lbClose = lightbox.querySelector(".lightbox__close");
    let lastTrigger = null;

    document.querySelectorAll("[data-lightbox-src]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        lastTrigger = btn;
        const src = btn.getAttribute("data-lightbox-src");
        const title = btn.getAttribute("data-lightbox-title") || "";
        const link = btn.getAttribute("data-lightbox-link") || "contact-us.html";

        if (lbImg) {
          lbImg.src = src;
          lbImg.alt = title;
        }
        if (lbTitle) lbTitle.textContent = title;
        if (lbLink) lbLink.href = link;

        lightbox.classList.add("is-open");
        lightbox.setAttribute("aria-hidden", "false");
        if (lbClose) lbClose.focus();
      });
    });

    function closeLightbox() {
      lightbox.classList.remove("is-open");
      lightbox.setAttribute("aria-hidden", "true");
      if (lastTrigger) lastTrigger.focus();
    }

    if (lbClose) lbClose.addEventListener("click", closeLightbox);
    lightbox.addEventListener("click", function (e) {
      if (e.target === lightbox) closeLightbox();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && lightbox.classList.contains("is-open")) {
        closeLightbox();
      }
    });
  }

  // 4. Contact Inquiry Form (Client-side validation + honest static-site dispatch options)
  const inquiryForm = document.getElementById("showroom-inquiry-form");
  if (inquiryForm) {
    const nameInput = document.getElementById("inq-name");
    const phoneInput = document.getElementById("inq-phone");
    const categoryInput = document.getElementById("inq-category");
    const messageInput = document.getElementById("inq-message");
    const fileInput = document.getElementById("inq-photo");
    const summaryBox = document.getElementById("inquiry-summary");
    const summaryPreview = document.getElementById("inquiry-summary-text");
    const waDispatchLink = document.getElementById("inquiry-whatsapp-link");
    const copyBtn = document.getElementById("inquiry-copy-btn");
    const copyFeedback = document.getElementById("inquiry-copy-feedback");

    function setError(input, errId, show) {
      const err = document.getElementById(errId);
      if (input) input.classList.toggle("is-invalid", show);
      if (err) err.classList.toggle("is-visible", show);
    }

    inquiryForm.addEventListener("submit", function (e) {
      e.preventDefault();
      let valid = true;

      const nameVal = (nameInput.value || "").trim();
      const phoneVal = (phoneInput.value || "").replace(/\s+/g, "");
      const catVal = (categoryInput.value || "").trim();
      const msgVal = (messageInput.value || "").trim();
      const fileName = fileInput && fileInput.files && fileInput.files[0] ? fileInput.files[0].name : "";

      if (nameVal.length < 2) {
        setError(nameInput, "err-name", true);
        valid = false;
      } else {
        setError(nameInput, "err-name", false);
      }

      if (!/^[+\d][\d\s-]{8,14}$/.test(phoneVal)) {
        setError(phoneInput, "err-phone", true);
        valid = false;
      } else {
        setError(phoneInput, "err-phone", false);
      }

      if (!catVal) {
        setError(categoryInput, "err-category", true);
        valid = false;
      } else {
        setError(categoryInput, "err-category", false);
      }

      if (msgVal.length < 6) {
        setError(messageInput, "err-message", true);
        valid = false;
      } else {
        setError(messageInput, "err-message", false);
      }

      if (!valid) {
        if (summaryBox) summaryBox.classList.remove("is-visible");
        return;
      }

      const composed =
        "Hello Patel Trading Co., I would like to know more about " +
        catVal +
        ".\nName: " +
        nameVal +
        "\nMobile: " +
        phoneVal +
        "\nDetails: " +
        msgVal +
        (fileName ? "\nReference photo noted: " + fileName + " (please attach in WhatsApp chat)." : "") +
        "\nPlease share the available options and pricing.";

      if (summaryPreview) summaryPreview.textContent = composed;
      if (waDispatchLink) {
        waDispatchLink.href =
          "https://wa.me/919824425808?text=" + encodeURIComponent(composed);
      }
      if (summaryBox) {
        summaryBox.classList.add("is-visible");
        summaryBox.scrollIntoView({ behavior: "smooth", block: "nearest" });
      }
    });

    if (copyBtn && summaryPreview) {
      copyBtn.addEventListener("click", function () {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(summaryPreview.textContent).then(function () {
            if (copyFeedback) copyFeedback.textContent = "Inquiry details copied to clipboard.";
          });
        }
      });
    }
  }
})();
