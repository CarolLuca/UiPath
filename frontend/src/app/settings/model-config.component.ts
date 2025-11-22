import { Component } from "@angular/core";

interface ModelProfile {
  name: string;
  model: string;
  description: string;
}

@Component({
  selector: "app-model-config",
  templateUrl: "./model-config.component.html",
  styleUrls: ["./model-config.component.css"],
})
export class ModelConfigComponent {
  modelProfiles: ModelProfile[] = [
    { name: "fast_demo", model: "gpt-4.1-mini", description: "Fast iteration & sheet edits" },
    { name: "quality", model: "gpt-4.1", description: "Deeper analysis, slower" },
  ];
  selected = "fast_demo";
}
